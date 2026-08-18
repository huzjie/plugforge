# -*- coding: utf-8 -*-
"""Namespace management for plugin ownership."""
from __future__ import annotations

import re
from typing import Dict, List

_NS_RE = re.compile(r"^[a-z][a-z0-9-_]{1,63}$")


class NamespaceManager:
    """Maps namespaces to owners; enforces ownership on publish."""

    def __init__(self):
        self._owners: Dict[str, str] = {}

    def claim(self, namespace: str, owner: str) -> None:
        ns = self.validate(namespace)
        if ns in self._owners and self._owners[ns] != owner:
            raise PermissionError(f"namespace '{ns}' already owned by "
                                  f"'{self._owners[ns]}'")
        self._owners[ns] = owner

    def owner_of(self, namespace: str) -> str:
        return self._owners.get(namespace, "")

    def release(self, namespace: str, owner: str) -> None:
        if self._owners.get(namespace) == owner:
            del self._owners[namespace]

    def list(self) -> List[Dict[str, str]]:
        return [{"namespace": k, "owner": v}
                for k, v in sorted(self._owners.items())]

    @staticmethod
    def validate(namespace: str) -> str:
        ns = namespace.strip().lower()
        if not _NS_RE.match(ns):
            raise ValueError(f"invalid namespace: {namespace!r}")
        return ns
