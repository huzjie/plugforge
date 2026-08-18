# -*- coding: utf-8 -*-
"""Rollback to a previous plugin version."""
from __future__ import annotations

import shutil
from pathlib import Path
from typing import Optional

from ..core.store import PluginStore


class Rollback:
    def __init__(self, store: PluginStore):
        self.store = store
        self.backup_dir = self.store.root / ".backups"

    def snapshot(self, name: str) -> Optional[Path]:
        src = self.store.plugin_dir(name)
        if not src.exists():
            return None
        backup = self.backup_dir / name
        if backup.exists():
            shutil.rmtree(backup)
        backup.mkdir(parents=True, exist_ok=True)
        shutil.copytree(src, backup, dirs_exist_ok=True)
        return backup

    def restore(self, name: str) -> bool:
        backup = self.backup_dir / name
        if not backup.exists():
            return False
        target = self.store.plugin_dir(name)
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(backup, target)
        return True
