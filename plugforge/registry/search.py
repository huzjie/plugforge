# -*- coding: utf-8 -*-
"""Search service over the plugin index."""
from __future__ import annotations

from typing import List, Optional

from ..core.models import PluginMetadata, SearchQuery
from .index import InvertedIndex


class SearchService:
    def __init__(self, index: InvertedIndex):
        self.index = index

    def query(self, q: SearchQuery) -> List[PluginMetadata]:
        candidates = self.index.search(q.text)
        metas = [self.index._docs[n] for n in candidates
                 if n in self.index._docs]
        metas = [m for m in metas if self._filter(m, q)]
        metas = self._sort(metas, q.sort)
        return metas[q.offset:q.offset + q.limit]

    def _filter(self, m: PluginMetadata, q: SearchQuery) -> bool:
        if q.category and m.category != q.category:
            return False
        if q.tags and not any(t in m.tags for t in q.tags):
            return False
        if q.license and m.license != q.license:
            return False
        if q.author and m.author != q.author:
            return False
        if q.platform and q.platform not in m.platforms:
            return False
        return True

    def _sort(self, metas: List[PluginMetadata],
              sort: str) -> List[PluginMetadata]:
        if sort == "name":
            return sorted(metas, key=lambda m: m.name)
        if sort == "updated":
            return sorted(metas, key=lambda m: m.name, reverse=True)
        return metas  # relevance already sorted
