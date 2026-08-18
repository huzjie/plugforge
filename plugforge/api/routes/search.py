# -*- coding: utf-8 -*-
"""Search endpoint."""
from __future__ import annotations

from ...core.models import SearchQuery


def register(router, registry, version):
    @router.get("/search")
    async def search(q: str = "", category: str = "", sort: str = "relevance",
                     limit: int = 50, offset: int = 0):
        query = SearchQuery(text=q, category=category, sort=sort,
                            limit=min(limit, 200), offset=offset)
        results = registry.search.query(query)
        return {"query": q, "total": len(results),
                "results": [m.to_dict() for m in results]}
