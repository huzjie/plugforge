# -*- coding: utf-8 -*-
"""Utility helpers (pure stdlib)."""
from .semver import SemVer, VersionRange
from .crypto import sha256_hex, sha256_file, ed25519_generate, ed25519_sign, ed25519_verify
from .hashing import HashChain, hash_chain_verify
from .fs import expand_path, ensure_dir, safe_join, atomic_write
from .jsonutil import dumps, loads, canonical_json
from .text import slugify, normalize_name

__all__ = [
    "SemVer", "VersionRange",
    "sha256_hex", "sha256_file", "ed25519_generate", "ed25519_sign", "ed25519_verify",
    "HashChain", "hash_chain_verify",
    "expand_path", "ensure_dir", "safe_join", "atomic_write",
    "dumps", "loads", "canonical_json",
    "slugify", "normalize_name",
]
