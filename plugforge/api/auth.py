# -*- coding: utf-8 -*-
"""Simple bearer-token auth for the API (optional)."""
from __future__ import annotations

import hmac


def make_dependency(token: str):
    if not token:
        return None

    try:
        from fastapi import Header, HTTPException
    except ImportError:  # pragma: no cover
        return None

    def _verify(authorization: str = Header(default="")):
        if not authorization.startswith("Bearer "):
            raise HTTPException(status_code=401, detail="missing bearer token")
        supplied = authorization[len("Bearer "):]
        if not hmac.compare_digest(supplied, token):
            raise HTTPException(status_code=401, detail="invalid token")

    return _verify
