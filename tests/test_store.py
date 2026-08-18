# -*- coding: utf-8 -*-
import tempfile

from plugforge.core.store import PluginStore


def test_store_roundtrip():
    store = PluginStore(tempfile.mkdtemp())
    store.record_install("demo", "1.0.0", None, "/tmp/demo")
    assert store.is_installed("demo")
    assert store.installed_version("demo") == "1.0.0"
    store.record_remove("demo")
    assert not store.is_installed("demo")
