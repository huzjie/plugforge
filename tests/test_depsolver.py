# -*- coding: utf-8 -*-
from plugforge.depsolver.resolver import DependencyResolver


def test_resolve_order(registry):
    plan = DependencyResolver(registry).resolve("demo", "1.0.0")
    names = [p["name"] for p in plan]
    assert names.index("http-client") < names.index("demo")
