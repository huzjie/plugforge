# -*- coding: utf-8 -*-
"""Detection of suspicious / dangerous API usage patterns in plugin source.

Groups APIs into buckets that inform a capability-based permission model:
network, filesystem, process, crypto, credential access.
"""
from __future__ import annotations

import re
from typing import Dict, List

CAPABILITIES: Dict[str, List[str]] = {
    "network": [
        r"requests\.(get|post|put|delete|head)",
        r"urllib\.request",
        r"httpx\.",
        r"\bsocket\.",
        r"fetch\s*\(",
        r"axios\.",
        r"WebSocket",
        r"http\.client",
    ],
    "filesystem": [
        r"open\s*\(",
        r"os\.(remove|rename|mkdir|makedirs|chmod|chown)",
        r"shutil\.",
        r"pathlib\.",
        r"fs\.(readFile|writeFile|unlink|rmdir)",
        r"\bwrite\(",
    ],
    "process": [
        r"subprocess\.",
        r"os\.(system|exec|spawn|fork|kill)",
        r"child_process\.",
        r"\bexec\s*\(",
        r"\beval\s*\(",
    ],
    "crypto": [
        r"cryptography\.",
        r"Crypto\.",
        r"\bcrypto\.",
        r"hashlib\.",
        r"nacl\.",
    ],
    "credentials": [
        r"getenv\s*\(",
        r"os\.environ",
        r"process\.env",
        r"aws_access_key",
        r"id_rsa",
        r"private_key",
        r"kubeconfig",
    ],
}


def detect_capabilities(source: str) -> Dict[str, List[str]]:
    """Return {capability: [matched_pattern, ...]}."""
    found: Dict[str, List[str]] = {}
    for cap, patterns in CAPABILITIES.items():
        hits = []
        for pat in patterns:
            if re.search(pat, source):
                hits.append(pat)
        if hits:
            found[cap] = hits
    return found


def capability_summary(source: str) -> Dict[str, bool]:
    caps = detect_capabilities(source)
    return {k: bool(v) for k, v in {
        "network": caps.get("network", []),
        "filesystem": caps.get("filesystem", []),
        "process": caps.get("process", []),
        "crypto": caps.get("crypto", []),
        "credentials": caps.get("credentials", []),
    }.items()}
