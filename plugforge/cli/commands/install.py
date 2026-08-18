# -*- coding: utf-8 -*-
"""install: install a plugin from a directory or registry."""
from __future__ import annotations

from pathlib import Path

from ...core.store import PluginStore
from ...installer.installer import PluginInstaller
from ...registry.service import RegistryService
from ...utils.fs import expand_path


def run(args, cfg) -> int:
    store = PluginStore(expand_path(cfg.get("store", {}).get("path", "~/.plugforge")))
    installer = PluginInstaller(store, registry=RegistryService(), config=cfg)
    version = args.version

    # install from a local directory if it exists
    src = Path(args.name)
    if src.is_dir():
        result = installer.install_from_dir(args.name, version or "0.0.0", src)
        print(_fmt(result))
        return 0 if result.success else 1

    reg = RegistryService()
    from .search import _seed_demo
    _seed_demo(reg)
    try:
        pkg = reg.get(args.name)
    except Exception:
        print("plugin not found: " + args.name)
        return 1
    release = pkg.latest_release()
    v = version if version != "latest" else release.version
    result = installer.install_from_dir(args.name, v, _stub_dir(), release)
    print(_fmt(result))
    return 0 if result.success else 1


def _fmt(r):
    if r.success:
        return "installed " + r.name + "@" + r.version + " -> " + r.path
    return "install failed: " + r.message


def _stub_dir():
    import tempfile
    d = tempfile.mkdtemp(prefix="plugforge-stub-")
    return Path(d)
