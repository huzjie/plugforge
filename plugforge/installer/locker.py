# -*- coding: utf-8 -*-
"""Lockfile management for reproducible installs."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

from ..utils.fs import atomic_write


class Lockfile:
    def __init__(self, path: Path):
        self.path = Path(path)
        self.data = self._load()

    def _load(self) -> dict:
        if self.path.is_file():
            try:
                return json.loads(self.path.read_text("utf-8"))
            except Exception:
                return {"plugins": {}, "generated_by": "plugforge"}
        return {"plugins": {}, "generated_by": "plugforge"}

    def pin(self, name: str, version: str, sha256: str, deps: List[str]) -> None:
        self.data["plugins"][name] = {
            "version": version, "sha256": sha256, "dependencies": deps,
        }

    def get(self, name: str) -> Dict:
        return self.data["plugins"].get(name, {})

    def save(self) -> None:
        atomic_write(self.path, json.dumps(self.data, ensure_ascii=False, indent=2))

    def as_dict(self) -> dict:
        return self.data
