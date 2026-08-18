# -*- coding: utf-8 -*-
"""SQLite-backed registry storage (stdlib sqlite3)."""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Dict, List, Optional

from ..core.models import PluginMetadata, Release, SecurityReport

_SCHEMA = """
CREATE TABLE IF NOT EXISTS plugins (
    name TEXT PRIMARY KEY,
    metadata TEXT NOT NULL,
    downloads INTEGER DEFAULT 0,
    updated_at TEXT
);
CREATE TABLE IF NOT EXISTS releases (
    name TEXT NOT NULL,
    version TEXT NOT NULL,
    release TEXT NOT NULL,
    PRIMARY KEY (name, version)
);
CREATE TABLE IF NOT EXISTS security (
    name TEXT NOT NULL,
    version TEXT NOT NULL,
    report TEXT,
    PRIMARY KEY (name, version)
);
CREATE INDEX IF NOT EXISTS idx_releases_name ON releases(name);
"""


class SqliteRegistry:
    """A persistent registry backed by a single SQLite file."""

    def __init__(self, path: str):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(self.path), check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(_SCHEMA)
        self.conn.commit()

    def upsert_plugin(self, meta: PluginMetadata, release: Release) -> None:
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO plugins(name, metadata, updated_at) VALUES(?,?,?) "
            "ON CONFLICT(name) DO UPDATE SET metadata=excluded.metadata, "
            "updated_at=excluded.updated_at",
            (meta.name, json.dumps(meta.to_dict(), ensure_ascii=False),
             release.published_at),
        )
        cur.execute(
            "INSERT INTO releases(name, version, release) VALUES(?,?,?) "
            "ON CONFLICT(name, version) DO UPDATE SET release=excluded.release",
            (meta.name, meta.version, json.dumps(release.to_dict(), ensure_ascii=False)),
        )
        self.conn.commit()

    def get_plugin(self, name: str) -> Optional[Dict]:
        cur = self.conn.cursor()
        row = cur.execute(
            "SELECT name, metadata, downloads, updated_at FROM plugins WHERE name=?",
            (name,)).fetchone()
        if not row:
            return None
        return {
            "name": row["name"],
            "metadata": json.loads(row["metadata"]),
            "downloads": row["downloads"],
            "updated_at": row["updated_at"],
        }

    def get_release(self, name: str, version: str) -> Optional[dict]:
        cur = self.conn.cursor()
        row = cur.execute(
            "SELECT release FROM releases WHERE name=? AND version=?",
            (name, version)).fetchone()
        return json.loads(row["release"]) if row else None

    def list_plugins(self) -> List[dict]:
        cur = self.conn.cursor()
        out = []
        for row in cur.execute(
                "SELECT name, metadata, downloads, updated_at FROM plugins ORDER BY name"):
            out.append({
                "name": row["name"],
                "metadata": json.loads(row["metadata"]),
                "downloads": row["downloads"],
                "updated_at": row["updated_at"],
            })
        return out

    def incr_downloads(self, name: str, by: int = 1) -> None:
        self.conn.execute(
            "UPDATE plugins SET downloads = downloads + ? WHERE name = ?",
            (by, name))
        self.conn.commit()

    def save_security(self, name: str, version: str, report: SecurityReport) -> None:
        self.conn.execute(
            "INSERT INTO security(name, version, report) VALUES(?,?,?) "
            "ON CONFLICT(name, version) DO UPDATE SET report=excluded.report",
            (name, version, json.dumps(report.to_dict(), ensure_ascii=False)))
        self.conn.commit()

    def get_security(self, name: str, version: str) -> Optional[dict]:
        cur = self.conn.cursor()
        row = cur.execute(
            "SELECT report FROM security WHERE name=? AND version=?",
            (name, version)).fetchone()
        return json.loads(row["report"]) if row else None

    def close(self) -> None:
        self.conn.close()
