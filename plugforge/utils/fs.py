# -*- coding: utf-8 -*-
"""Filesystem helpers (safe path handling)."""
from __future__ import annotations

import os
import shutil
import tempfile
from pathlib import Path


def expand_path(path: str) -> Path:
    return Path(os.path.expandvars(os.path.expanduser(path)))


def ensure_dir(path: str | Path) -> Path:
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def safe_join(base: str | Path, *parts: str) -> Path:
    """Join and ensure the result stays within ``base`` (no path traversal)."""
    base = Path(base).resolve()
    target = base.joinpath(*parts).resolve()
    if base != target and base not in target.parents:
        raise ValueError(f"path escape attempt: {parts}")
    return target


def atomic_write(path: str | Path, data: str | bytes, encoding: str = "utf-8") -> None:
    p = Path(path)
    ensure_dir(p.parent)
    fd, tmp = tempfile.mkstemp(dir=str(p.parent), prefix=".tmp-")
    try:
        with os.fdopen(fd, "wb") as f:
            if isinstance(data, str):
                f.write(data.encode(encoding))
            else:
                f.write(data)
        os.replace(tmp, str(p))
    except Exception:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def rmtree_safe(path: str | Path) -> None:
    p = Path(path)
    if p.exists():
        shutil.rmtree(p)
