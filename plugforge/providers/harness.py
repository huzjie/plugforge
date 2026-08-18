# -*- coding: utf-8 -*-
"""DeepSeek Harness (Cordis plugin) adapter."""
from __future__ import annotations

from .base import ProviderAdapter


class HarnessAdapter(ProviderAdapter):
    framework = "harness"

    def to_native(self, plugin_meta) -> dict:
        return {
            "cordis": {
                "name": plugin_meta.name,
                "version": plugin_meta.version,
            },
            "service": {
                "entry": plugin_meta.entrypoint,
            },
            "capabilities": list(plugin_meta.runtime.get("capabilities", [])),
        }
