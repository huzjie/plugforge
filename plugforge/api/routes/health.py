# -*- coding: utf-8 -*-
"""Health / readiness endpoints."""
from __future__ import annotations


def register(router, registry, version):
    @router.get("/healthz")
    async def healthz():
        return {"status": "ok", "version": version}

    @router.get("/readyz")
    async def readyz():
        return {"status": "ready", "plugins": len(registry.list())}

    @router.get("/version")
    async def version_info():
        return {"version": version}
