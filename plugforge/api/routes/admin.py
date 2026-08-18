# -*- coding: utf-8 -*-
"""Admin endpoints (stats, namespaces)."""
from __future__ import annotations


def register(router, registry, version):
    @router.get("/stats")
    async def stats():
        plugins = registry.list()
        return {
            "plugins": len(plugins),
            "categories": sorted({m.category for m in plugins}),
            "total_releases": sum(len(registry.get(m.name).releases) for m in plugins),
        }

    @router.get("/namespaces")
    async def namespaces():
        return {"namespaces": registry._namespaces.list()}
