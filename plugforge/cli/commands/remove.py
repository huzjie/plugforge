# -*- coding: utf-8 -*-
"""remove: uninstall a plugin."""
from __future__ import annotations

import shutil

from ...core.store import PluginStore
from ...utils.fs import expand_path


def run(args, cfg) -> int:
    store = PluginStore(expand_path(cfg.get("store", {}).get("path", "~/.plugforge")))
    if not store.is_installed(args.name):
        print("not installed: " + args.name)
        return 1
    d = store.plugin_dir(args.name)
    if d.exists():
        shutil.rmtree(d)
    store.record_remove(args.name)
    print("removed " + args.name)
    return 0
