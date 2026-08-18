# -*- coding: utf-8 -*-
"""Install a plugin package into the local store."""
from __future__ import annotations

import shutil
import time
from pathlib import Path
from typing import Optional

from ..core.models import InstallResult, Release
from ..core.store import PluginStore
from ..errors import InstallError
from ..utils.fs import ensure_dir, safe_join
from ..security.scanner import SecurityScanner
from .downloader import Downloader
from .locker import Lockfile


class PluginInstaller:
    def __init__(self, store: PluginStore, registry=None, config: dict = None,
                 downloader: Optional[Downloader] = None):
        self.store = store
        self.registry = registry
        self.config = config or {}
        self.downloader = downloader or Downloader(
            timeout=self.config.get("installer", {}).get("timeout", 120))
        self.scanner = SecurityScanner()

    def install_from_dir(self, name: str, version: str, source_dir: Path,
                         release: Optional[Release] = None,
                         scan: bool = True) -> InstallResult:
        start = time.time()
        target = self.store.plugin_dir(name)
        if scan:
            report = self.scanner.scan(name, version, source_dir)
            if report.severity in ("critical", "high"):
                return InstallResult(name=name, version=version, path=str(target),
                                     success=False,
                                     message="security scan blocked install (severity=" +
                                             report.severity + ")")
        if target.exists():
            shutil.rmtree(target)
        ensure_dir(target)
        shutil.copytree(source_dir, target, dirs_exist_ok=True)
        self.store.record_install(name, version, release, str(target))
        return InstallResult(name=name, version=version, path=str(target),
                             success=True, seconds=round(time.time() - start, 2))

    def install_from_url(self, name: str, version: str, url: str,
                         release: Optional[Release] = None) -> InstallResult:
        cache = ensure_dir(Path(self.config.get("installer", {}).get("cache_dir",
                            "~/.plugforge/cache")))
        archive = self.downloader.download(url, cache / (name + "-" + version + ".tar.gz"))
        # extract into a staging dir (support tar.gz / zip)
        staging = cache / ("stage-" + name + "-" + version)
        if staging.exists():
            shutil.rmtree(staging)
        staging.mkdir(parents=True)
        self._extract(archive, staging)
        return self.install_from_dir(name, version, staging, release)

    def _extract(self, archive: Path, dest: Path) -> None:
        name = archive.name
        if name.endswith(".tar.gz") or name.endswith(".tgz"):
            import tarfile
            with tarfile.open(archive) as tf:
                tf.extractall(dest)
        elif name.endswith(".zip"):
            import zipfile
            with zipfile.ZipFile(archive) as zf:
                zf.extractall(dest)
        else:
            raise InstallError("unsupported archive format: " + name)
