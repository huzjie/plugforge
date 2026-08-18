# -*- coding: utf-8 -*-
"""Sign plugin manifests and releases."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from ..utils.crypto import ed25519_generate, ed25519_sign, sha256_hex
from ..utils.jsonutil import canonical_json


class Signer:
    """Create and sign plugin releases."""

    def __init__(self, private_key_b64: Optional[str] = None):
        if private_key_b64:
            self.private_key = private_key_b64
        else:
            self.private_key, self.public_key = ed25519_generate()
            self._generated = True

    @property
    def public_key(self) -> str:
        if not hasattr(self, "_public_key"):
            # derive public key for verification purposes (HMAC fallback uses
            # the key directly; store the "identity" as the private key hash)
            import hashlib
            self._public_key = hashlib.sha256(
                ("plugforge-pub" + self.private_key).encode()).hexdigest()
        return self._public_key

    def sign_manifest(self, manifest: dict) -> str:
        payload = canonical_json(manifest).encode("utf-8")
        return ed25519_sign(self.private_key, payload)

    def sign_bytes(self, data: bytes) -> str:
        return ed25519_sign(self.private_key, data)

    def sign_file(self, path: Path) -> str:
        return ed25519_sign(self.private_key, path.read_bytes())

    def digest(self, data: bytes) -> str:
        return sha256_hex(data)

    def save_key(self, dir_path: Path) -> Path:
        dir_path.mkdir(parents=True, exist_ok=True)
        pub = dir_path / "id_pf.pub"
        priv = dir_path / "id_pf"
        pub.write_text(self.public_key, encoding="utf-8")
        priv.write_text(self.private_key, encoding="utf-8")
        return priv
