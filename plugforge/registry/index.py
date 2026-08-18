# -*- coding: utf-8 -*-
"""In-memory inverted index for plugin search."""
from __future__ import annotations

import re
from collections import defaultdict
from typing import Dict, List, Set

from ..core.models import PluginMetadata


class InvertedIndex:
    """Token -> plugin-name postings with simple relevance scoring."""

    def __init__(self):
        self._postings: Dict[str, Set[str]] = defaultdict(set)
        self._docs: Dict[str, PluginMetadata] = {}

    def add(self, meta: PluginMetadata) -> None:
        self._docs[meta.name] = meta
        for tok in self._tokenize(meta):
            self._postings[tok].add(meta.name)

    def remove(self, name: str) -> None:
        meta = self._docs.pop(name, None)
        if meta:
            for tok in self._tokenize(meta):
                self._postings[tok].discard(name)

    def search(self, text: str) -> List[str]:
        tokens = [t for t in self._tokenize_text(text)]
        if not tokens:
            return list(self._docs.keys())
        scores: Dict[str, int] = defaultdict(int)
        for tok in tokens:
            for name in self._postings.get(tok, set()):
                scores[name] += 1
        ranked = sorted(scores.keys(), key=lambda n: (-scores[n], n))
        return ranked

    def _tokenize(self, meta: PluginMetadata) -> Set[str]:
        blob = " ".join([
            meta.name, meta.description, meta.author, meta.category,
            meta.license, " ".join(meta.keywords), " ".join(meta.tags),
        ])
        return self._tokenize_text(blob)

    @staticmethod
    def _tokenize_text(text: str) -> Set[str]:
        return set(re.findall(r"[a-z0-9][a-z0-9_\-]{1,}", text.lower()))
