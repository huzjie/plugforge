# -*- coding: utf-8 -*-
import tempfile

from plugforge.db.sqlite import SqliteRegistry
from plugforge.core.models import PluginMetadata, Release


def test_sqlite_roundtrip():
    db = SqliteRegistry(tempfile.mktemp(suffix=".db"))
    db.upsert_plugin(
        PluginMetadata(name="x", version="1.0.0", description="d", entrypoint="e"),
        Release(name="x", version="1.0.0"))
    assert db.get_plugin("x")["name"] == "x"
    db.close()
