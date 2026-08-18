# -*- coding: utf-8 -*-
"""verify: verify a manifest signature."""
from __future__ import annotations

import json
from pathlib import Path

from ...signature.verifier import Verifier


def run(args, cfg) -> int:
    path = Path(args.manifest)
    if not path.is_file():
        print("manifest not found: " + args.manifest)
        return 1
    data = json.loads(path.read_text("utf-8"))
    sig = data.get("signature", "")
    pub = args.public_key or data.get("public_key", "")
    if not sig or not pub:
        print("manifest is missing 'signature' or 'public_key'")
        return 1
    manifest = {k: v for k, v in data.items() if k not in ("signature", "public_key")}
    try:
        Verifier.verify_manifest(pub, manifest, sig)
        print("signature valid")
        return 0
    except Exception as e:  # noqa: BLE001
        print("signature INVALID: " + str(e))
        return 1
