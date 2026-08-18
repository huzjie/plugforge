# -*- coding: utf-8 -*-
"""Dependency graph utilities."""
from __future__ import annotations

from collections import defaultdict
from typing import Dict, List, Set


class DependencyGraph:
    def __init__(self):
        self._edges: Dict[str, Set[str]] = defaultdict(set)

    def add_dependency(self, name: str, depends_on: str) -> None:
        self._edges[name].add(depends_on)

    def neighbors(self, name: str) -> Set[str]:
        return self._edges.get(name, set())

    def topological_order(self) -> List[str]:
        """Return install order (dependencies first). Raise on cycle."""
        visited: Set[str] = set()
        visiting: Set[str] = set()
        order: List[str] = []

        def visit(node: str):
            if node in visiting:
                raise ValueError("dependency cycle detected at: " + node)
            if node in visited:
                return
            visiting.add(node)
            for dep in sorted(self._edges.get(node, set())):
                visit(dep)
            visiting.remove(node)
            visited.add(node)
            order.append(node)

        for node in sorted(self._edges.keys()):
            visit(node)
        return order

    def has_cycle(self) -> bool:
        try:
            self.topological_order()
            return False
        except ValueError:
            return True

    def nodes(self) -> Set[str]:
        nodes: Set[str] = set(self._edges.keys())
        for deps in self._edges.values():
            nodes |= deps
        return nodes
