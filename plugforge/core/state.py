# -*- coding: utf-8 -*-
"""Application state holder."""
from __future__ import annotations

from typing import Any, Dict, Optional


class AppState:
    """Simple key-value runtime state shared across components."""

    def __init__(self):
        self._data: Dict[str, Any] = {}

    def set(self, key: str, value: Any) -> None:
        self._data[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)

    def delete(self, key: str) -> None:
        self._data.pop(key, None)

    def as_dict(self) -> dict:
        return dict(self._data)
