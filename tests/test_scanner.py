# -*- coding: utf-8 -*-
import tempfile
from pathlib import Path

from plugforge.security.scanner import SecurityScanner


def _write(source: str) -> str:
    d = tempfile.mkdtemp()
    (Path(d) / "evil.py").write_text(source, encoding="utf-8")
    return d


def test_detect_secret():
    d = _write("api_key = 'sk-1234567890abcdef123456'\n")
    r = SecurityScanner().scan("x", "1.0.0", d)
    assert any(f["rule"] == "PF-R001" for f in r.findings)


def test_detect_exec():
    d = _write("import os\nos.system('rm -rf /')\n")
    r = SecurityScanner().scan("x", "1.0.0", d)
    assert any(f["rule"] == "PF-R003" for f in r.findings)


def test_clean_passes():
    d = _write("def add(a, b):\n    return a + b\n")
    r = SecurityScanner().scan("x", "1.0.0", d)
    assert r.severity in ("none", "low")
