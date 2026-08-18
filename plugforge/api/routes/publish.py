# -*- coding: utf-8 -*-
"""Publish endpoint."""
from __future__ import annotations

from ...core.models import PluginMetadata, Release, SecurityReport
from ...security.scanner import SecurityScanner
from ...security.report import SecurityReporter
from ...signature.signer import Signer


def register(router, registry, version, scanner: SecurityScanner = None):
    scanner = scanner or SecurityScanner()

    @router.post("/publish")
    async def publish(body: dict):
        name = body.get("name", "")
        ver = body.get("version", "")
        # build metadata
        meta = PluginMetadata(
            name=name, version=ver,
            description=body.get("description", ""),
            author=body.get("author", ""),
            license=body.get("license", "Apache-2.0"),
            keywords=body.get("keywords", []),
            category=body.get("category", "general"),
            tags=body.get("tags", []),
            platforms=body.get("platforms", ["harness", "generic"]),
            dependencies=body.get("dependencies", {}),
            entrypoint=body.get("entrypoint", ""),
        )
        registry.verify_publish(meta)
        release = Release(
            name=name, version=ver,
            sha256=body.get("sha256", ""),
            tarball_url=body.get("tarball_url", ""),
            publisher=body.get("publisher", ""),
            signature=body.get("signature", ""),
        )
        registry.publish(meta, release)
        # security scan (mock — scans a temp empty dir; real dirs via upload)
        report = scanner.scan(name, ver, _empty_dir())
        registry.attach_security(name, ver, report)
        return {"ok": True, "name": name, "version": ver,
                "message": "published", "security": report.to_dict()}


def _empty_dir():
    import tempfile
    d = tempfile.mkdtemp(prefix="plugforge-scan-")
    return d
