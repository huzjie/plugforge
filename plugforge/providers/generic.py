# -*- coding: utf-8 -*-
"""Generic adapter (identity passthrough)."""
from __future__ import annotations

from .base import ProviderAdapter


class GenericAdapter(ProviderAdapter):
    framework = "generic"

    def to_native(self, plugin_meta) -> dict:
        return {
            "name": plugin_meta.name,
            "version": plugin_meta.version,
            "entrypoint": plugin_meta.entrypoint,
            "dependencies": plugin_meta.dependencies,
        }
