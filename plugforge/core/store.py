# -*- coding: utf-8 -*-
"""Local plugin store: tracks installed plugins on disk (JSON + dirs)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List, Optional

from ..utils.fs import ensure_dir, atomic_write
from ..utils.semver import SemVer
from .models import Release


class PluginStore:
    """Manages the local installation directory and its manifest."""

    def __init__(self, root: str):
        self.root = ensure_dir(Path(root))
        self.manifest_path = self.root / "manifest.json"
        self.manifest = self._load_manifest()

    def _load_manifest(self) -> dict:
        if self.manifest_path.is_file():
            try:
                return json.loads(self.manifest_path.read_text(encoding="utf-8"))
            except Exception:
                return {"plugins": {}}
        return {"plugins": {}}

    def _save(self) -> None:
        atomic_write(self.manifest_path,
                     json.dumps(self.manifest, ensure_ascii=False, indent=2))

    def is_installed(self, name: str) -> bool:
        return name in self.manifest.get("plugins", {})

    def installed_version(self, name: str) -> Optional[str]:
        p = self.manifest.get("plugins", {}).get(name)
        return p.get("version") if p else None

    def record_install(self, name: str, version: str, release: Optional[Release],
                       path: str) -> None:
        self.manifest.setdefault("plugins", {})[name] = {
            "version": version,
            "path": path,
            "sha256": release.sha256 if release else "",
            "installed_at": release.published_at if release else "",
        }
        self._save()

    def record_remove(self, name: str) -> None:
        self.manifest.get("plugins", {}).pop(name, None)
        self._save()

    def list_installed(self) -> List[dict]:
        return [
            {"name": k, **v}
            for k, v in sorted(self.manifest.get("plugins", {}).items())
        ]

    def plugin_dir(self, name: str) -> Path:
        return self.root / name

    def newer_available(self, name: str, version: str) -> bool:
        cur = self.installed_version(name)
        if not cur:
            return True
        try:
            return SemVer.parse(version) > SemVer.parse(cur)
        except ValueError:
            return False
