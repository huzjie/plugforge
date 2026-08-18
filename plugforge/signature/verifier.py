# -*- coding: utf-8 -*-
"""Verify signatures on plugin releases."""
from __future__ import annotations

from ..errors import SignatureError
from ..utils.crypto import ed25519_verify, sha256_hex
from ..utils.jsonutil import canonical_json


class Verifier:
    @staticmethod
    def verify_manifest(public_key_b64: str, manifest: dict, signature_b64: str) -> bool:
        payload = canonical_json(manifest).encode("utf-8")
        ok = ed25519_verify(public_key_b64, payload, signature_b64)
        if not ok:
            raise SignatureError("manifest signature verification failed")
        return True

    @staticmethod
    def verify_sha256(expected: str, data: bytes) -> bool:
        actual = sha256_hex(data)
        if actual != expected:
            raise SignatureError(
                "sha256 mismatch: expected " + expected + " got " + actual)
        return True
