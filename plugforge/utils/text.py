# -*- coding: utf-8 -*-
"""Text / identifier helpers."""
from __future__ import annotations

import re

_SLUG_RE = re.compile(r"[^a-z0-9\-_]+")
_NAME_RE = re.compile(r"^[a-z][a-z0-9-_]{1,63}$")


def slugify(text: str, max_len: int = 64) -> str:
    t = text.lower().strip()
    t = re.sub(r"[^a-z0-9\-_]+", "-", t)
    t = re.sub(r"-+", "-", t).strip("-")
    return t[:max_len]


def normalize_name(name: str) -> str:
    """Validate/normalize a plugin name to ``[a-z][a-z0-9-_]{1,63}``."""
    n = name.strip().lower().replace(" ", "-")
    n = re.sub(r"[^a-z0-9\-_]", "-", n)
    n = re.sub(r"-+", "-", n).strip("-")
    if not _NAME_RE.match(n):
        raise ValueError(f"invalid plugin name: {name!r}")
    return n
