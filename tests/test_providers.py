# -*- coding: utf-8 -*-
from plugforge.providers import HarnessAdapter, LangChainAdapter, GenericAdapter
from plugforge.core.models import PluginMetadata


def test_adapters():
    meta = PluginMetadata(name="x", version="1.0.0", description="d",
                          entrypoint="x:run")
    assert HarnessAdapter().to_native(meta)["cordis"]["name"] == "x"
    assert LangChainAdapter().to_native(meta)["class_path"] == "x.run"
    assert GenericAdapter().to_native(meta)["entrypoint"] == "x:run"
