# -*- coding: utf-8 -*-
"""CVSS 3.1 base score calculator (stdlib only)."""
from __future__ import annotations

import math
from typing import Dict

_AV = {"N": 0.85, "A": 0.62, "L": 0.55, "P": 0.2}
_AC = {"L": 0.77, "H": 0.44}
_PR = {"N": 0.85, "L": 0.62, "H": 0.27}
_PR_SCOPE = {"N": 0.85, "L": 0.68, "H": 0.5}
_UI = {"N": 0.85, "R": 0.62}
_S = {"U": 6.42, "C": 7.52}
_CIA = {"H": 0.56, "L": 0.22, "N": 0.0}


def cvss3_base(av="N", ac="L", pr="N", ui="N", s="U", c="N", i="N", a="N") -> float:
    """Compute CVSS 3.1 base score from base metrics."""
    pr_weight = _PR if s == "U" else _PR_SCOPE
    iss = 1 - ((1 - _CIA[c]) * (1 - _CIA[i]) * (1 - _CIA[a]))
    impact = _S[s] * iss if s == "U" else _S[s] * (iss - 0.029) - 3.25 * (iss - 0.02) ** 15
    exploit = 8.22 * _AV[av] * _AC[ac] * pr_weight[pr] * _UI[ui]
    if impact <= 0:
        return 0.0
    score = impact + exploit if s == "U" else 1.08 * (impact + exploit)
    return round(min(10.0, max(0.0, score)), 1)


class CvssScorer:
    """Map a severity level to a representative CVSS 3.1 vector + score."""

    _MAP: Dict[str, dict] = {
        "critical": {"av": "N", "ac": "L", "pr": "N", "ui": "N", "s": "C",
                     "c": "H", "i": "H", "a": "H"},
        "high": {"av": "N", "ac": "L", "pr": "N", "ui": "N", "s": "U",
                 "c": "H", "i": "H", "a": "N"},
        "medium": {"av": "N", "ac": "L", "pr": "L", "ui": "N", "s": "U",
                   "c": "L", "i": "L", "a": "N"},
        "low": {"av": "L", "ac": "H", "pr": "L", "ui": "R", "s": "U",
                "c": "L", "i": "N", "a": "N"},
        "info": {"av": "N", "ac": "H", "pr": "H", "ui": "R", "s": "U",
                 "c": "N", "i": "N", "a": "N"},
    }

    def score(self, severity: str) -> float:
        vec = self._MAP.get(severity, self._MAP["info"])
        return cvss3_base(**vec)

    def vector(self, severity: str) -> str:
        vec = self._MAP.get(severity, self._MAP["info"])
        return ("CVSS:3.1/AV:" + vec["av"] + "/AC:" + vec["ac"] +
                "/PR:" + vec["pr"] + "/UI:" + vec["ui"] + "/S:" + vec["s"] +
                "/C:" + vec["c"] + "/I:" + vec["i"] + "/A:" + vec["a"])
