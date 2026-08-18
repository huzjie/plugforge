# -*- coding: utf-8 -*-
"""scan: run the security scanner over a directory."""
from __future__ import annotations

from ...security.scanner import SecurityScanner
from ...security.report import SecurityReporter


def run(args, cfg) -> int:
    scanner = SecurityScanner()
    report = scanner.scan(args.name, args.version, args.source)
    if args.format == "json":
        print(SecurityReporter.to_json(report))
    elif args.format == "html":
        print(SecurityReporter.to_html(report))
    else:
        print(SecurityReporter.to_markdown(report))
    return 0 if report.passed else 1
