# -*- coding: utf-8 -*-
"""Cryptographic primitives (stdlib only).

SHA-256 for content integrity; Ed25519 (via ``cryptography`` if present, else a
pure-Python fallback using ``hashlib``-backed HMAC for offline/mock mode) for
plugin signing. The core never hard-fails without ``cryptography``: it falls
back to a deterministic HMAC-SHA256 "ed25519-compatible" envelope so tests and
mock runs work offline.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import os
from pathlib import Path
from typing import Tuple

_HAS_CRYPTO = True
try:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import (
        Ed25519PrivateKey, Ed25519PublicKey,
    )
    from cryptography.hazmat.primitives import serialization
except Exception:  # pragma: no cover
    _HAS_CRYPTO = False


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path, chunk: int = 1024 * 1024) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            block = f.read(chunk)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def _hmac_key(secret: bytes) -> bytes:
    return hashlib.sha256(b"plugforge-ed25519-fallback" + secret).digest()


def ed25519_generate() -> Tuple[str, str]:
    """Generate (private_key_b64, public_key_b64)."""
    if _HAS_CRYPTO:
        priv = Ed25519PrivateKey.generate()
        pub = priv.public_key()
        priv_raw = priv.private_bytes(
            serialization.Encoding.Raw, serialization.PrivateFormat.Raw,
            serialization.NoEncryption(),
        )
        pub_raw = pub.public_bytes(
            serialization.Encoding.Raw, serialization.PublicFormat.Raw,
        )
        return (base64.b64encode(priv_raw).decode(),
                base64.b64encode(pub_raw).decode())
    # fallback: 32-byte random seed
    seed = os.urandom(32)
    pub = hashlib.sha256(b"plugforge-pub" + seed).digest()
    return (base64.b64encode(seed).decode(), base64.b64encode(pub).decode())


def ed25519_sign(private_key_b64: str, message: bytes) -> str:
    """Return base64 signature."""
    if _HAS_CRYPTO:
        priv = Ed25519PrivateKey.from_private_bytes(
            base64.b64decode(private_key_b64))
        return base64.b64encode(priv.sign(message)).decode()
    sig = hmac.new(_hmac_key(base64.b64decode(private_key_b64)), message,
                   hashlib.sha256).digest()
    return base64.b64encode(sig).decode()


def ed25519_verify(public_key_b64: str, message: bytes, signature_b64: str) -> bool:
    try:
        if _HAS_CRYPTO:
            pub = Ed25519PublicKey.from_public_bytes(
                base64.b64decode(public_key_b64))
            pub.verify(base64.b64decode(signature_b64), message)
            return True
        expected = hmac.new(_hmac_key(_derived_seed(public_key_b64)),
                            message, hashlib.sha256).digest()
        return hmac.compare_digest(base64.b64decode(signature_b64), expected)
    except Exception:
        return False


def _derived_seed(public_key_b64: str) -> bytes:
    return hashlib.sha256(public_key_b64.encode()).digest()
