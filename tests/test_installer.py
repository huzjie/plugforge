# -*- coding: utf-8 -*-
import tempfile
from pathlib import Path

from plugforge.core.store import PluginStore
from plugforge.installer.installer import PluginInstaller


def test_install_dir():
    d = tempfile.mkdtemp()
    src = Path(tempfile.mkdtemp())
    (src / "main.py").write_text("print('hi')\n", encoding="utf-8")
    store = PluginStore(tempfile.mkdtemp())
    res = PluginInstaller(store).install_from_dir("demo", "1.0.0", src, scan=False)
    assert res.success
    assert store.is_installed("demo")
