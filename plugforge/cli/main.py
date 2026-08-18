# -*- coding: utf-8 -*-
"""plugforge CLI entry point."""
from __future__ import annotations

import argparse
import sys

from ..version import __version__
from ..config import load_config
from ..logging import setup_logging


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="plugforge",
        description="AI Agent plugin registry, security & supply-chain governance",
    )
    p.add_argument("--version", action="version", version="plugforge " + __version__)
    p.add_argument("--config", default=None, help="config file (yaml/json)")
    p.add_argument("--verbose", action="store_true", help="debug logging")

    sub = p.add_subparsers(dest="command", required=True)

    sub.add_parser("search", help="search plugins").add_argument("query", nargs="?")
    sub.add_parser("list", help="list installed plugins")
    sub.add_parser("doctor", help="diagnose environment")

    ip = sub.add_parser("install", help="install a plugin")
    ip.add_argument("name")
    ip.add_argument("--version", default="latest")

    pb = sub.add_parser("publish", help="publish a plugin")
    pb.add_argument("--name", required=True)
    pb.add_argument("--version", required=True)
    pb.add_argument("--entrypoint", required=True)
    pb.add_argument("--description", default="")
    pb.add_argument("--source", help="source directory to scan")
    pb.add_argument("--license", default="Apache-2.0")

    sc = sub.add_parser("scan", help="scan a plugin directory")
    sc.add_argument("source")
    sc.add_argument("--name", default="adhoc")
    sc.add_argument("--version", default="0.0.0")
    sc.add_argument("--format", choices=["json", "markdown", "html"], default="markdown")

    vf = sub.add_parser("verify", help="verify a manifest signature")
    vf.add_argument("manifest")
    vf.add_argument("--public-key", default="")

    rm = sub.add_parser("remove", help="remove an installed plugin")
    rm.add_argument("name")

    sv = sub.add_parser("serve", help="start the API server")
    sv.add_argument("--host", default=None)
    sv.add_argument("--port", type=int, default=None)

    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    cfg = load_config(args.config)
    setup_logging(cfg.get("logging", {}).get("level", "INFO") if not args.verbose else "DEBUG")

    from .commands import run
    return run(args, cfg)


if __name__ == "__main__":
    sys.exit(main())
