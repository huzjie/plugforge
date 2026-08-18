# -*- coding: utf-8 -*-
"""Resolve a plugin's dependency set into a concrete install plan."""
from __future__ import annotations

from typing import Dict, List, Optional, Set

from ..errors import DependencyError, VersionConflictError
from ..utils.semver import SemVer, VersionRange
from .graph import DependencyGraph


class DependencyResolver:
    """Given a registry and a root plugin, produce an ordered install plan.

    Uses a straightforward backtracking resolution: pick the highest available
    version satisfying each range, detect conflicts, and emit a topological
    order. Suitable for the typical (small) dependency trees of agent plugins.
    """

    def __init__(self, registry):
        self.registry = registry
        self._resolved: Dict[str, str] = {}

    def resolve(self, name: str, version: str) -> List[Dict[str, str]]:
        self._resolved = {}
        self._resolve_one(name, version, set())
        graph = DependencyGraph()
        for n, v in self._resolved.items():
            pkg = self.registry.get(n)
            for dep, rng in pkg.metadata.dependencies.items():
                graph.add_dependency(n, dep)
        plan = []
        for node in graph.topological_order():
            plan.append({"name": node, "version": self._resolved.get(node, "*")})
        # ensure the root is included even if it had no deps
        known = {p["name"] for p in plan}
        for n, v in self._resolved.items():
            if n not in known:
                plan.append({"name": n, "version": v})
        return plan

    def _resolve_one(self, name: str, version: str, stack: Set[str]) -> None:
        if name in stack:
            raise DependencyError("dependency cycle: " + name)
        if name in self._resolved:
            return
        pkg = self.registry.get(name)
        target = self._pick(pkg, version)
        stack.add(name)
        for dep, rng in pkg.metadata.dependencies.items():
            self._resolve_one(dep, rng, stack)
        stack.remove(name)
        self._resolved[name] = target

    def _pick(self, pkg, version: str) -> str:
        releases = sorted(pkg.releases, key=lambda r: SemVer.parse(r.version))
        if not releases:
            raise DependencyError("plugin has no releases: " + pkg.metadata.name)
        # exact version requested
        if version and version not in ("*", "latest"):
            try:
                rng = VersionRange(version)
            except ValueError:
                rng = None
            if rng is not None:
                for r in reversed(releases):
                    if rng.match(r.version):
                        return r.version
                raise VersionConflictError(
                    "no release of " + pkg.metadata.name + " satisfies " + version)
            # treat as exact
            if any(r.version == version for r in releases):
                return version
            raise VersionConflictError(
                "unknown version " + version + " for " + pkg.metadata.name)
        return releases[-1].version
