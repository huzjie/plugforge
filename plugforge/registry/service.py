# -*- coding: utf-8 -*-
"""RegistryService: the central registry API (memory or sqlite-backed)."""
from __future__ import annotations

from typing import List, Optional

from ..core.models import PluginMetadata, Release, PluginPackage, SecurityReport
from ..errors import NotFoundError, VersionConflictError, SecurityError
from ..utils.semver import SemVer
from ..utils.text import normalize_name
from .index import InvertedIndex
from .namespaces import NamespaceManager
from .search import SearchService


class RegistryService:
    """Plugin registry: publish, retrieve, search, security attach."""

    def __init__(self, storage=None):
        self._storage = storage
        self._plugins: dict = {}
        self._namespaces = NamespaceManager()
        self._index = InvertedIndex()
        self.search = SearchService(self._index)

    # ---- publish ---------------------------------------------------------
    def publish(self, meta: PluginMetadata, release: Release) -> PluginPackage:
        name = normalize_name(meta.name)
        meta.name = name
        existing = self._plugins.get(name)
        if existing:
            latest = existing.latest_release()
            if latest and SemVer.parse(meta.version) <= SemVer.parse(latest.version):
                raise VersionConflictError(
                    f"version {meta.version} <= existing {latest.version}")
        pkg = self._plugins.get(name, PluginPackage(metadata=meta))
        pkg.metadata = meta
        pkg.releases.append(release)
        self._plugins[name] = pkg
        self._index.remove(name)
        self._index.add(meta)
        if self._storage is not None:
            self._storage.upsert_plugin(meta, release)
        return pkg

    def get(self, name: str) -> PluginPackage:
        name = normalize_name(name)
        pkg = self._plugins.get(name)
        if pkg:
            return pkg
        if self._storage is not None:
            data = self._storage.get_plugin(name)
            if data:
                meta = PluginMetadata.from_dict(data["metadata"])
                return PluginPackage(metadata=meta)
        raise NotFoundError(f"plugin not found: {name}")

    def get_release(self, name: str, version: str) -> Release:
        pkg = self.get(name)
        for r in pkg.releases:
            if r.version == version:
                return r
        raise NotFoundError(f"release not found: {name}@{version}")

    def list(self) -> List[PluginMetadata]:
        if self._plugins:
            return [p.metadata for p in self._plugins.values()]
        if self._storage is not None:
            return [PluginMetadata.from_dict(d["metadata"])
                    for d in self._storage.list_plugins()]
        return []

    def attach_security(self, name: str, version: str,
                        report: SecurityReport) -> None:
        pkg = self.get(name)
        pkg.security = report
        if self._storage is not None:
            self._storage.save_security(name, version, report)

    def verify_publish(self, meta: PluginMetadata) -> None:
        """Validate metadata before publishing (never raises SecurityError)."""
        normalize_name(meta.name)
        SemVer.parse(meta.version)  # raises ValueError if invalid
        if not meta.description:
            raise ValueError("description is required")
        if not meta.entrypoint:
            raise ValueError("entrypoint is required")
