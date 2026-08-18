# -*- coding: utf-8 -*-
"""CLI command dispatch."""
from __future__ import annotations

from . import (search, install, publish, scan, verify, doctor, list_cmd,
               remove, serve)


def run(args, cfg) -> int:
    handlers = {
        "search": search.run,
        "install": install.run,
        "publish": publish.run,
        "scan": scan.run,
        "verify": verify.run,
        "doctor": doctor.run,
        "list": list_cmd.run,
        "remove": remove.run,
        "serve": serve.run,
    }
    handler = handlers.get(args.command)
    if handler is None:
        print("unknown command: " + args.command)
        return 2
    return handler(args, cfg)
