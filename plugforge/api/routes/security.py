# -*- coding: utf-8 -*-
"""Security scan endpoints."""
from __future__ import annotations

import tempfile

from ...security.scanner import SecurityScanner
from ...security.report import SecurityReporter


def register(router, registry, version, scanner: SecurityScanner = None):
    scanner = scanner or SecurityScanner()

    @router.get("/plugins/{name}/security")
    async def get_security(name: str):
        pkg = registry.get(name)
        if pkg.security is None:
            return {"name": name, "scanned": False}
        return pkg.security.to_dict()

    @router.post("/scan")
    async def scan(body: dict):
        name = body.get("name", "adhoc")
        ver = body.get("version", "0.0.0")
        source = body.get("source", "")
        import os
        d = tempfile.mkdtemp(prefix="plugforge-scan-")
        if source:
            p = os.path.join(d, "sample.py")
            with open(p, "w", encoding="utf-8") as f:
                f.write(source)
        report = scanner.scan(name, ver, d)
        return report.to_dict()
