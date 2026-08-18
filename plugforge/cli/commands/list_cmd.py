# -*- coding: utf-8 -*-
"""list: show installed plugins."""
from __future__ import annotations

from ...core.store import PluginStore
from ...utils.fs import expand_path


def run(args, cfg) -> int:
    store = PluginStore(expand_path(cfg.get("store", {}).get("path", "~/.plugforge")))
    installed = store.list_installed()
    if not installed:
        print("no plugins installed")
        return 0
    for p in installed:
        print("  " + p["name"] + "  " + p.get("version", "?") + "  " + p.get("path", ""))
    return 0
