# -*- coding: utf-8 -*-
"""Dependency scanning: build an SBOM and check for known-bad packages."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Dict, List

KNOWN_BAD_PYPI = {
    "rrequests": "typosquat of requests (credential theft)",
    "urllib3x": "typosquat of urllib3 (exfiltration)",
    "pycryptodomex-legacy": "fake crypto library",
    "coloramaa": "typosquat of colorama",
    "secrettoken": "harvests environment secrets",
}
KNOWN_BAD_NPM = {
    "lodas": "typosquat of lodash",
    "request-promise-native": "deprecated, prototype pollution",
    "event-stream-extra": "known supply-chain compromise",
}


class DependencyScanner:
    """Parses dependency manifests and flags risky / blocklisted packages."""

    def __init__(self, bad_pypi: Dict[str, str] = None,
                 bad_npm: Dict[str, str] = None):
        self.bad_pypi = bad_pypi or KNOWN_BAD_PYPI
        self.bad_npm = bad_npm or KNOWN_BAD_NPM

    def scan_dir(self, root) -> Dict:
        root = Path(root)
        sbom = {"components": [], "blocklisted": [], "summary": {}}
        if (root / "requirements.txt").is_file():
            self._scan_pypi(root / "requirements.txt", sbom)
        if (root / "pyproject.toml").is_file():
            self._scan_pypi(root / "pyproject.toml", sbom)
        if (root / "package.json").is_file():
            self._scan_npm(root / "package.json", sbom)
        sbom["summary"] = {
            "total": len(sbom["components"]),
            "blocklisted": len(sbom["blocklisted"]),
        }
        return sbom

    def _scan_pypi(self, path: Path, sbom: Dict) -> None:
        text = path.read_text(encoding="utf-8", errors="replace")
        for line in text.splitlines():
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("["):
                continue
            pkg = line.split("==")[0].split(">=")[0].split("<=")[0].split("~=")[0].strip()
            if not pkg or not pkg[0].isalpha():
                continue
            self._add_component(sbom, pkg, "pypi", line)

    def _scan_npm(self, path: Path, sbom: Dict) -> None:
        try:
            data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            return
        deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
        for pkg, ver in deps.items():
            self._add_component(sbom, pkg, "npm", pkg + "@" + str(ver))

    def _add_component(self, sbom: Dict, name: str, ecosystem: str, spec: str) -> None:
        sbom["components"].append({
            "name": name, "ecosystem": ecosystem, "spec": spec,
            "sha256": hashlib.sha256(name.encode()).hexdigest()[:16],
        })
        block = self.bad_pypi.get(name) or self.bad_npm.get(name)
        if block:
            sbom["blocklisted"].append({
                "name": name, "ecosystem": ecosystem, "reason": block,
            })
