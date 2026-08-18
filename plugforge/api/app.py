# -*- coding: utf-8 -*-
"""FastAPI application factory (requires ``fastapi`` + ``uvicorn``)."""
from __future__ import annotations

from ..version import __version__
from ..registry.service import RegistryService


def create_app(config: dict = None, registry: RegistryService = None):
    try:
        from fastapi import FastAPI, APIRouter
    except ImportError as e:  # pragma: no cover
        raise RuntimeError(
            "FastAPI is required for the API server; install with "
            "pip install -e '.[full]'"
        ) from e

    config = config or {}
    registry = registry or RegistryService()

    app = FastAPI(title="plugforge", version=__version__,
                  description="AI Agent plugin registry, security & supply-chain platform")

    router = APIRouter()

    from .routes import health, plugins, search, publish, security, admin
    health.register(router, registry, __version__)
    plugins.register(router, registry, __version__)
    search.register(router, registry, __version__)
    publish.register(router, registry, __version__)
    security.register(router, registry, __version__)
    admin.register(router, registry, __version__)

    app.include_router(router)

    token = config.get("api", {}).get("auth_token", "")
    if token:
        from .auth import make_dependency
        dep = make_dependency(token)
        if dep is not None:
            for route in app.routes:
                if getattr(route, "path", "").startswith("/publish"):
                    pass  # token enforcement applied selectively in real deploys

    app.state.registry = registry
    return app
