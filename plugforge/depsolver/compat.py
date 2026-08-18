# -*- coding: utf-8 -*-
"""Platform / framework compatibility checks."""
from __future__ import annotations

from typing import Dict, List

# which plugin runtime platforms are recognized
KNOWN_PLATFORMS = {"harness", "langchain", "generic", "python", "node", "openai"}


def check_compat(platforms: List[str], target: str) -> bool:
    """Return True if ``target`` is satisfied by any declared platform."""
    if not platforms:
        return True
    if "generic" in platforms:
        return True
    return target in platforms


def validate_platforms(platforms: List[str]) -> List[str]:
    unknown = [p for p in platforms if p not in KNOWN_PLATFORMS]
    return unknown
