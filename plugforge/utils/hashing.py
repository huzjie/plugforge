# -*- coding: utf-8 -*-
"""Hash-chain provenance: tamper-evident append-only audit log."""
from __future__ import annotations

import hashlib
from typing import Dict, List, Optional


def _h(prev: str, entry: dict) -> str:
    import json
    payload = json.dumps(entry, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(prev.encode() + b"|" + payload).hexdigest()


class HashChain:
    """An append-only, tamper-evident chain of events.

    Each link's hash commits to the previous link, so altering any historical
    entry invalidates every later link.
    """

    def __init__(self, genesis: str = "GENESIS"):
        self.genesis = genesis
        self._links: List[dict] = []

    def append(self, event: dict) -> str:
        prev = self.head()
        digest = _h(prev, event)
        self._links.append({"event": event, "hash": digest})
        return digest

    def head(self) -> str:
        if not self._links:
            return hashlib.sha256(self.genesis.encode()).hexdigest()
        return self._links[-1]["hash"]

    def to_dict(self) -> dict:
        return {"genesis": self.genesis, "links": self._links}

    @classmethod
    def from_dict(cls, data: dict) -> "HashChain":
        c = cls(genesis=data.get("genesis", "GENESIS"))
        c._links = data.get("links", [])
        return c

    def verify(self) -> bool:
        prev = hashlib.sha256(self.genesis.encode()).hexdigest()
        for link in self._links:
            if _h(prev, link["event"]) != link["hash"]:
                return False
            prev = link["hash"]
        return True


def hash_chain_verify(chain: dict) -> bool:
    return HashChain.from_dict(chain).verify()
