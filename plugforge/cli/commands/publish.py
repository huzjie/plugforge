# -*- coding: utf-8 -*-
"""publish: sign and publish a plugin to the local registry."""
from __future__ import annotations

from ...core.models import PluginMetadata, Release
from ...registry.service import RegistryService
from ...security.scanner import SecurityScanner
from ...signature.signer import Signer
from ...utils.crypto import sha256_hex


def run(args, cfg) -> int:
    signer = Signer()
    reg = RegistryService()
    meta = PluginMetadata(
        name=args.name, version=args.version,
        description=args.description, entrypoint=args.entrypoint,
        license=args.license, author=cfg.get("registry", {}).get("namespace", "anonymous"),
    )
    reg.verify_publish(meta)

    sha = ""
    if args.source:
        import os
        from pathlib import Path
        d = Path(args.source)
        if d.is_file():
            sha = sha256_hex(d.read_bytes())
        else:
            files = sorted(str(p) for p in d.rglob("*") if p.is_file())
            import hashlib
            h = hashlib.sha256()
            for f in files:
                h.update(f.encode())
                h.update(Path(f).read_bytes())
            sha = h.hexdigest()

    manifest = {"name": args.name, "version": args.version,
                "entrypoint": args.entrypoint, "sha256": sha}
    sig = signer.sign_manifest(manifest)
    release = Release(name=args.name, version=args.version, sha256=sha,
                      publisher=meta.author, signature=sig)
    reg.publish(meta, release)

    print("published " + args.name + "@" + args.version)
    print("  signature: " + sig[:32] + "...")
    if args.source:
        scanner = SecurityScanner()
        report = scanner.scan(args.name, args.version, args.source)
        print("  security : " + report.severity + " (" + str(len(report.findings)) + " findings)")
    return 0
