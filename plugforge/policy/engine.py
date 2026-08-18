# -*- coding: utf-8 -*-
"""Policy engine: evaluate install decisions against rules."""
from __future__ import annotations

from typing import Dict, List, Optional

from ..core.models import SecurityReport
from ..errors import PolicyError
from .license import LicensePolicy


class PolicyEngine:
    """Decide whether a plugin may be installed, based on configurable rules."""

    def __init__(self, config: Optional[dict] = None):
        cfg = config or {}
        self.deny_network = bool(cfg.get("policy", {}).get("deny_network", False))
        self.fail_on = cfg.get("security", {}).get("fail_on", "critical")
        self.license_policy = LicensePolicy(
            allow_copyleft=bool(cfg.get("policy", {}).get("allow_copyleft", False)),
            allow_unknown=bool(cfg.get("policy", {}).get("allow_unknown_license", True)),
        )

    def evaluate(self, metadata, report: Optional[SecurityReport]) -> List[str]:
        """Return list of violations (empty = allow)."""
        violations: List[str] = []
        if not self.license_policy.allowed(metadata.license):
            violations.append("license not allowed: " + metadata.license)
        if report is not None:
            order = {"none": 0, "info": 1, "low": 2, "medium": 3, "high": 4, "critical": 5}
            if order.get(report.severity, 0) >= order.get(self.fail_on, 5):
                violations.append("security severity '" + report.severity +
                                  "' exceeds fail_on '" + self.fail_on + "'")
        if self.deny_network and report is not None:
            caps = report.sbom.get("capabilities", {})
            if caps.get("network"):
                violations.append("network access denied by policy")
        return violations

    def allow(self, metadata, report: Optional[SecurityReport]) -> bool:
        return not self.evaluate(metadata, report)

    def enforce(self, metadata, report: Optional[SecurityReport]) -> None:
        violations = self.evaluate(metadata, report)
        if violations:
            raise PolicyError("; ".join(violations))
