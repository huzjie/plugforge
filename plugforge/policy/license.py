# -*- coding: utf-8 -*-
"""License classification and compliance."""
from __future__ import annotations

from typing import List, Set

PERMISSIVE = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "0BSD",
              "Unlicense", "Zlib", "MPL-2.0"}
COPYLEFT = {"GPL-2.0", "GPL-3.0", "AGPL-3.0", "LGPL-2.1", "LGPL-3.0", "EUPL-1.2"}
PROPRIETARY = {"Proprietary", "Commercial", "UNLICENSED", "All-Rights-Reserved"}


def classify(license_id: str) -> str:
    lic = (license_id or "").strip()
    if lic in PERMISSIVE:
        return "permissive"
    if lic in COPYLEFT:
        return "copyleft"
    if lic in PROPRIETARY:
        return "proprietary"
    return "unknown"


class LicensePolicy:
    def __init__(self, allow_copyleft: bool = False,
                 allow_unknown: bool = True):
        self.allow_copyleft = allow_copyleft
        self.allow_unknown = allow_unknown

    def allowed(self, license_id: str) -> bool:
        c = classify(license_id)
        if c == "permissive":
            return True
        if c == "copyleft":
            return self.allow_copyleft
        if c == "unknown":
            return self.allow_unknown
        return False  # proprietary
