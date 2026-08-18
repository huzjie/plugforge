# -*- coding: utf-8 -*-
"""Base provider adapter interface."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Dict, List


class ProviderAdapter(ABC):
    """Convert a plugforge plugin into a framework-native form."""

    framework = "generic"

    @abstractmethod
    def to_native(self, plugin_meta) -> dict:
        """Return a framework-specific manifest dict."""

    def install_hook(self, plugin_meta) -> List[str]:
        return []
