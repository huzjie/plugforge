# -*- coding: utf-8 -*-
"""Supply-chain provenance log backed by a hash chain."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

from ..utils.hashing import HashChain


class ProvenanceLog:
    """Records publish/install/verify events in a tamper-evident chain."""

    def __init__(self, path: Path = None):
        self.chain = HashChain()
        self.path = path
        if path and path.is_file():
            try:
                self.chain = HashChain.from_dict(json.loads(path.read_text("utf-8")))
            except Exception:
                self.chain = HashChain()

    def record(self, event_type: str, name: str, version: str, extra: Dict = None) -> str:
        digest = self.chain.append({
            "type": event_type, "name": name, "version": version,
            "extra": extra or {},
        })
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(
                json.dumps(self.chain.to_dict(), ensure_ascii=False, indent=2),
                encoding="utf-8")
        return digest

    def verify(self) -> bool:
        return self.chain.verify()

    def events(self) -> List[dict]:
        return [l["event"] for l in self.chain._links]

    def head(self) -> str:
        return self.chain.head()
