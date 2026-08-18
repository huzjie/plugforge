# -*- coding: utf-8 -*-
"""serve: start the FastAPI control plane."""
from __future__ import annotations


def run(args, cfg) -> int:
    from ...api.app import create_app
    from ...registry.service import RegistryService

    app = create_app(cfg, RegistryService())
    host = args.host or cfg.get("api", {}).get("host", "127.0.0.1")
    port = args.port or cfg.get("api", {}).get("port", 8000)

    try:
        import uvicorn
    except ImportError:
        print("uvicorn is required; install with: pip install -e '.[full]'")
        return 1

    uvicorn.run(app, host=host, port=port)
    return 0
