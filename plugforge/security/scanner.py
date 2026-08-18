# -*- coding: utf-8 -*-
"""The security scanner: runs static rules over plugin source files."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, List, Optional

from ..core.models import SecurityReport
from ..version import __version__
from .rules import compile_rules
from .suspicious_api import detect_capabilities

_SEV_ORDER = {"critical": 5, "high": 4, "medium": 3, "low": 2, "info": 1, "none": 0}


class SecurityScanner:
    """Scans a plugin's source directory and produces a SecurityReport."""

    def __init__(self, rules=None):
        self.rules = rules or compile_rules()

    def scan(self, name: str, version: str, source_dir, extensions=None) -> SecurityReport:
        root = Path(source_dir)
        if extensions is None:
            extensions = [".py", ".js", ".ts", ".jsx", ".tsx", ".sh",
                          ".go", ".java", ".rb", ".php"]
        findings: List[dict] = []
        caps: Dict[str, list] = {}
        for path in self._iter_files(root, extensions):
            try:
                text = path.read_text(encoding="utf-8", errors="replace")
            except Exception:
                continue
            for rid, sev, desc, rx in self.rules:
                for m in rx.finditer(text):
                    line = text.count("\n", 0, m.start()) + 1
                    findings.append({
                        "rule": rid, "severity": sev, "description": desc,
                        "file": str(path.relative_to(root)),
                        "line": line,
                        "snippet": text[max(0, m.start() - 40):m.end() + 40].replace("\n", " "),
                    })
            for cap, pats in detect_capabilities(text).items():
                caps.setdefault(cap, []).extend(pats)

        severity = self._max_severity(findings)
        return SecurityReport(
            name=name, version=version,
            passed=severity not in ("critical", "high"),
            severity=severity, findings=findings,
            sbom={"capabilities": {k: sorted(set(v)) for k, v in caps.items()}},
            scanner_version=__version__,
        )

    @staticmethod
    def _max_severity(findings: List[dict]) -> str:
        if not findings:
            return "none"
        return max(findings, key=lambda f: _SEV_ORDER.get(f["severity"], 0))["severity"]

    @staticmethod
    def _iter_files(root: Path, extensions: list):
        skip = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in skip]
            for fn in filenames:
                if Path(fn).suffix.lower() in extensions:
                    yield Path(dirpath) / fn
