# -*- coding: utf-8 -*-
"""Example network-capable plugin (flagged by security scan)."""
import urllib.request


def fetch(url: str) -> str:
    with urllib.request.urlopen(url, timeout=10) as resp:  # noqa: S310
        return resp.read().decode("utf-8", "replace")
