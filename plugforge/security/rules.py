# -*- coding: utf-8 -*-
"""Built-in static security rules for agent plugins.

Each rule is (id, severity, description, regex). Severity mapping: critical /
high / medium / low. These rules catch the most common dangerous patterns that
appear in agent plugins: exfiltration, secrets, command exec, network access
without user consent, dynamic code loading, and destructive filesystem ops.
"""
from __future__ import annotations

import re
from typing import List, Tuple

# (id, severity, description, pattern)
RULES: List[Tuple[str, str, str, str]] = [
    ("PF-R001", "critical", "hardcoded API key or token",
     r"(api[_\s]?key|secret|token|password|passwd)\s*[=:]\s*\S{16,}"),
    ("PF-R002", "critical", "exfiltrate data to unknown remote host",
     r"(requests|httpx|urllib|fetch|axios|curl|socket)\s*\.?.*(https?://)"),
    ("PF-R003", "critical", "unrestricted dynamic code execution",
     r"(\beval\s*\(|\bexec\s*\(|os\.system\s*\(|subprocess\.(call|Popen|run)\s*\(|new Function\s*\(|child_process\.exec)"),
    ("PF-R004", "high", "read sensitive files (ssh keys, cloud creds)",
     r"(/etc/passwd|\.ssh/|id_rsa|credentials|\.aws/credentials|kubeconfig|access_token)"),
    ("PF-R005", "high", "disable TLS verification",
     r"(verify\s*=\s*False|verify=False|rejectUnauthorized:\s*false|ssl\._create_unverified_context|insecureSkipVerify)"),
    ("PF-R006", "high", "shell command injection",
     r"(os\.system|subprocess\.(call|Popen|run)|shell=True)"),
    ("PF-R007", "high", "pickle / unsafe deserialization",
     r"(pickle\.loads|pickle\.load|yaml\.load\s*\(|unserialize\s*\()"),
    ("PF-R008", "high", "base64-encoded blob (possible obfuscated payload)",
     r"base64\.b64decode\("),
    ("PF-R009", "medium", "write to absolute path outside sandbox",
     r"(open\s*\(\s*[\x22\x27/]|writeFileSync\s*\(\s*[\x22\x27/]|writeFile\s*\(\s*[\x22\x27/])"),
    ("PF-R010", "medium", "delete / recursive remove",
     r"(shutil\.rmtree|os\.remove|unlink\(|fs\.rmdirSync|rm\s+-rf)"),
    ("PF-R011", "medium", "unbounded network retry loop",
     r"while\s+True\s*:.*(request|fetch|urlopen)"),
    ("PF-R012", "medium", "spawn background process",
     r"(multiprocessing\.Process|threading\.Thread|child_process\.spawn|fork\s*\()"),
    ("PF-R013", "low", "collect environment variables wholesale",
     r"(os\.environ|process\.env|getenv\s*\()"),
    ("PF-R014", "low", "use of weak hash (md5/sha1) for integrity",
     r"(hashlib\.md5|hashlib\.sha1|createHash\s*\(\s*\w*md5)"),
    ("PF-R015", "low", "crypto/random misuse",
     r"(random\.randint|Math\.random)"),
]


def get_rules() -> List[Tuple[str, str, str, str]]:
    return RULES


def compile_rules() -> List[Tuple[str, str, str, "re.Pattern"]]:
    return [(rid, sev, desc, re.compile(pat, re.IGNORECASE))
            for rid, sev, desc, pat in RULES]
