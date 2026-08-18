# -*- coding: utf-8 -*-
"""LangChain tool adapter."""
from __future__ import annotations

from .base import ProviderAdapter


class LangChainAdapter(ProviderAdapter):
    framework = "langchain"

    def to_native(self, plugin_meta) -> dict:
        return {
            "name": plugin_meta.name,
            "description": plugin_meta.description,
            "class_path": plugin_meta.entrypoint.replace(":", "."),
        }
