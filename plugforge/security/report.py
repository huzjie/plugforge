# -*- coding: utf-8 -*-
"""Render a SecurityReport into multiple formats."""
from __future__ import annotations

import json

from ..core.models import SecurityReport


class SecurityReporter:
    @staticmethod
    def to_json(report: SecurityReport) -> str:
        return json.dumps(report.to_dict(), ensure_ascii=False, indent=2)

    @staticmethod
    def to_markdown(report: SecurityReport) -> str:
        lines = [
            "# Security Report: " + report.name + "@" + report.version,
            "",
            "- **Verdict**: " + ("PASS" if report.passed else "FAIL"),
            "- **Severity**: `" + report.severity + "`",
            "- **CVSS**: " + str(report.cvss_score),
            "- **Findings**: " + str(len(report.findings)),
            "- **CWE**: " + (", ".join(report.cwe_ids) or "-"),
            "- **Scanned**: " + report.scanned_at,
            "",
        ]
        if report.findings:
            lines += ["## Findings", ""]
            for f in report.findings:
                lines.append("- `" + f["rule"] + "` [" + f["severity"] + "] " +
                             f["description"] + " - " + f["file"] + ":" + str(f["line"]))
            lines.append("")
        if report.sbom:
            lines += ["## SBOM / Capabilities", ""]
            for k, v in report.sbom.get("capabilities", {}).items():
                lines.append("- **" + k + "**: " + (", ".join(v) if v else "none"))
            lines.append("")
        return "\n".join(lines)

    @staticmethod
    def to_html(report: SecurityReport) -> str:
        md = SecurityReporter.to_markdown(report)
        esc = md.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        return "<html><body><pre>" + esc + "</pre></body></html>"
