# -*- coding: utf-8 -*-
"""search: query the plugin registry."""
from __future__ import annotations

from ...registry.service import RegistryService
from ...core.models import SearchQuery


def run(args, cfg) -> int:
    reg = RegistryService()
    _seed_demo(reg)
    results = reg.search.query(SearchQuery(text=args.query or "", limit=50))
    if not results:
        print("no plugins found")
        return 0
    for m in results:
        print("  " + m.name + "  v" + m.version + "  [" + m.category + "]")
        print("      " + m.description)
    return 0


def _seed_demo(reg):
    from ...core.models import PluginMetadata, Release
    if reg.list():
        return
    demo = [
        ("hello-world", "1.0.0", "A minimal example plugin", "general", "demo:greet"),
        ("calculator", "2.1.0", "Performs arithmetic via tools", "tools", "calc:run"),
        ("web-scraper", "0.9.0", "Scrapes web pages (network)", "network", "scraper:fetch"),
    ]
    for name, ver, desc, cat, ep in demo:
        reg.publish(
            PluginMetadata(name=name, version=ver, description=desc,
                           category=cat, entrypoint=ep, author="demo"),
            Release(name=name, version=ver),
        )
