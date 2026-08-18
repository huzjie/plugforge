# -*- coding: utf-8 -*-
from plugforge.policy.engine import PolicyEngine
from plugforge.core.models import PluginMetadata


def test_permissive_ok():
    meta = PluginMetadata(name="x", version="1.0.0", license="MIT",
                          description="d", entrypoint="e")
    assert PolicyEngine().allow(meta, None)


def test_copyleft_denied():
    meta = PluginMetadata(name="x", version="1.0.0", license="GPL-3.0",
                          description="d", entrypoint="e")
    assert not PolicyEngine().allow(meta, None)
