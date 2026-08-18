# -*- coding: utf-8 -*-
import tempfile
from pathlib import Path

from plugforge.security.depscan import DependencyScanner


def test_blocklist():
    d = tempfile.mkdtemp()
    (Path(d) / "requirements.txt").write_text(
        "requests==2.31.0\nrrequests==1.0.0\n", encoding="utf-8")
    sbom = DependencyScanner().scan_dir(d)
    assert any(c["name"] == "rrequests" for c in sbom["blocklisted"])
    assert sbom["summary"]["total"] >= 2
