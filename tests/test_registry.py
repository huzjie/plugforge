# -*- coding: utf-8 -*-
from plugforge.core.models import PluginMetadata, Release, SearchQuery
from plugforge.registry.service import RegistryService
from plugforge.errors import NotFoundError, VersionConflictError


def test_publish_and_get(registry):
    pkg = registry.get("demo")
    assert pkg.metadata.version == "1.0.0"


def test_version_conflict(registry):
    from plugforge.core.models import PluginMetadata, Release
    try:
        registry.publish(
            PluginMetadata(name="demo", version="0.9.0",
                           description="d", entrypoint="d:run"),
            Release(name="demo", version="0.9.0"))
        assert False
    except VersionConflictError:
        assert True


def test_not_found(registry):
    try:
        registry.get("nope")
        assert False
    except NotFoundError:
        assert True


def test_search(registry):
    results = registry.search.query(SearchQuery(text="http"))
    assert any(m.name == "http-client" for m in results)
