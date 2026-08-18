# -*- coding: utf-8 -*-
from plugforge.utils.crypto import (
    ed25519_generate, ed25519_sign, ed25519_verify, sha256_hex,
)


def test_sha256():
    assert sha256_hex(b"abc") == "ba7816bf8f01cfea414140de5dae2223" \
        "b00361a396177a9cb410ff61f20015ad"


def test_sign_verify():
    priv, pub = ed25519_generate()
    sig = ed25519_sign(priv, b"hello")
    assert ed25519_verify(pub, b"hello", sig)
    assert not ed25519_verify(pub, b"hello2", sig)
