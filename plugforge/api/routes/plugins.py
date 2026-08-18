# -*- coding: utf-8 -*-
"""Plugin CRUD endpoints."""
from __future__ import annotations

from ...core.models import PluginMetadata, Release


def register(router, registry, version):
    @router.get("/plugins")
    async def list_plugins():
        return {"total": len(registry.list()),
                "plugins": [m.to_dict() for m in registry.list()]}

    @router.get("/plugins/{name}")
    async def get_plugin(name: str):
        pkg = registry.get(name)
        return pkg.to_dict()

    @router.get("/plugins/{name}/releases")
    async def list_releases(name: str):
        pkg = registry.get(name)
        return {"name": name,
                "releases": [r.to_dict() for r in pkg.releases]}

    @router.get("/plugins/{name}/releases/{version}")
    async def get_release(name: str, version: str):
        rel = registry.get_release(name, version)
        return rel.to_dict()
