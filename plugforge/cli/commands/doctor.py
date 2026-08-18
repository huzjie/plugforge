# -*- coding: utf-8 -*-
"""doctor: diagnose environment and report component health."""
from __future__ import annotations


def run(args, cfg) -> int:
    import platform
    print("plugforge doctor")
    print("  python      : " + platform.python_version())
    print("  store path  : " + cfg.get("store", {}).get("path", "~/.plugforge"))
    print("  registry url: " + (cfg.get("registry", {}).get("url") or "(local)"))
    print("  llm provider: " + cfg.get("security", {}).get("llm", {}).get("provider", "mock"))

    from ...utils.crypto import ed25519_generate
    try:
        priv, pub = ed25519_generate()
        print("  crypto      : OK (keygen working)")
    except Exception as e:  # noqa: BLE001
        print("  crypto      : FAIL (" + str(e) + ")")

    from ...security.rules import get_rules
    print("  static rules: " + str(len(get_rules())))

    from ...utils.semver import SemVer
    v = SemVer.parse("1.2.3")
    print("  semver      : OK (" + str(v) + ")")

    try:
        import fastapi  # noqa: F401
        print("  fastapi     : installed")
    except ImportError:
        print("  fastapi     : NOT installed (pip install -e '.[full]')")

    print("  => ready")
    return 0
