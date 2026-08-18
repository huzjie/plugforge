# -*- coding: utf-8 -*-
"""Strict SemVer 2.0.0 parsing, comparison and range matching (stdlib only)."""
from __future__ import annotations

import re
from functools import total_ordering
from typing import Optional, Tuple

_SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$"
)


@total_ordering
class SemVer:
    """A semantic version."""

    __slots__ = ("major", "minor", "patch", "prerelease", "build")

    def __init__(self, major: int, minor: int, patch: int,
                 prerelease: Optional[str] = None, build: Optional[str] = None):
        self.major = major
        self.minor = minor
        self.patch = patch
        self.prerelease = prerelease
        self.build = build

    @classmethod
    def parse(cls, text: str) -> "SemVer":
        if isinstance(text, SemVer):
            return text
        text = text.strip()
        if text.lower().startswith("v"):
            text = text[1:]
        # accept partial versions like "1" or "1.2" -> "1.0.0" / "1.2.0"
        core, _, pre = text.partition("-")
        core_parts = core.split(".")
        if len(core_parts) < 3 and all(p.isdigit() for p in core_parts if p):
            core_parts += ["0"] * (3 - len(core_parts))
            text = ".".join(core_parts) + ("-" + pre if pre else "")
        m = _SEMVER_RE.match(text)
        if not m:
            raise ValueError(f"invalid semantic version: {text!r}")
        return cls(int(m.group(1)), int(m.group(2)), int(m.group(3)),
                   m.group(4), m.group(5))

    def _cmp_key(self) -> Tuple[int, int, int, tuple]:
        if self.prerelease is None:
            pre: tuple = ((1,),)   # released version > any prerelease
        else:
            pre = tuple((-1 if p.isdigit() else 0, int(p) if p.isdigit() else p)
                        for p in self.prerelease.split("."))
        return (self.major, self.minor, self.patch, pre)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SemVer):
            return NotImplemented
        return self._cmp_key() == other._cmp_key()

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, SemVer):
            return NotImplemented
        return self._cmp_key() < other._cmp_key()

    def __hash__(self) -> int:
        return hash(self._cmp_key())

    def __str__(self) -> str:
        s = f"{self.major}.{self.minor}.{self.patch}"
        if self.prerelease:
            s += f"-{self.prerelease}"
        if self.build:
            s += f"+{self.build}"
        return s

    def __repr__(self) -> str:
        return f"SemVer({str(self)!r})"


class VersionRange:
    """Match a version against a range expression.

    Supported operators: ==, !=, >, >=, <, <=, ~ (tilde), ^ (caret),
    and comma-separated compound ranges (``>=1.2.0,<2.0.0``), plus ``*``.
    """

    def __init__(self, expr: str):
        self.expr = expr.strip()
        self._parts = [p.strip() for p in self.expr.split(",") if p.strip()]

    def match(self, version: str | SemVer) -> bool:
        v = SemVer.parse(version) if not isinstance(version, SemVer) else version
        for part in self._parts:
            if not self._match_single(part, v):
                return False
        return True

    def _match_single(self, part: str, v: SemVer) -> bool:
        if part in ("*", "", "x", "X"):
            return True
        if part.startswith("^"):
            base = SemVer.parse(part[1:])
            upper = (base.major + 1 if base.major > 0 or base.minor > 0 or base.patch > 0
                     else 0, 0, 0)
            if base.major > 0:
                hi = SemVer(base.major + 1, 0, 0)
            elif base.minor > 0:
                hi = SemVer(0, base.minor + 1, 0)
            else:
                hi = SemVer(0, 0, base.patch + 1)
            return base <= v < hi
        if part.startswith("~"):
            base = SemVer.parse(part[1:])
            hi = SemVer(base.major, base.minor + 1, 0)
            return base <= v < hi
        op = "=="
        rest = part
        for cand in (">=", "<=", "==", "!=", ">", "<"):
            if part.startswith(cand):
                op, rest = cand, part[len(cand):]
                break
        target = SemVer.parse(rest)
        if op == "==":
            return v == target
        if op == "!=":
            return v != target
        if op == ">":
            return v > target
        if op == ">=":
            return v >= target
        if op == "<":
            return v < target
        if op == "<=":
            return v <= target
        return False

    def __repr__(self) -> str:
        return f"VersionRange({self.expr!r})"
