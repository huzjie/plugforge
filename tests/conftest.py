# -*- coding: utf-8 -*-
"""Shared fixtures."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pytest


@pytest.fixture
def registry():
    from plugforge.registry.service import RegistryService
    from plugforge.core.models import PluginMetadata, Release
    reg = RegistryService()
    reg.publish(
        PluginMetadata(name="http-client", version="2.1.0",
                       description="http client", entrypoint="hc:run"),
        Release(name="http-client", version="2.1.0"),
    )
    reg.publish(
        PluginMetadata(name="demo", version="1.0.0",
                       description="demo plugin", entrypoint="d:run",
                       dependencies={"http-client": "^2.0.0"}),
        Release(name="demo", version="1.0.0"),
    )
    return reg
