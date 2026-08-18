# -*- coding: utf-8 -*-
"""Pydantic schemas (imported lazily; requires ``fastapi`` + ``pydantic``)."""
from __future__ import annotations

from typing import Any, Dict, List, Optional

try:
    from pydantic import BaseModel, Field
except ImportError:  # pragma: no cover
    BaseModel = object  # type: ignore
    Field = lambda *a, **k: None  # noqa: E731


class _Base(BaseModel):
    pass


class PluginIn(_Base):
    name: str = Field(..., description="plugin name")
    version: str = Field(..., description="SemVer version")
    description: str = Field("", description="short description")
    author: str = ""
    license: str = "Apache-2.0"
    keywords: List[str] = []
    category: str = "general"
    tags: List[str] = []
    platforms: List[str] = ["harness", "generic"]
    dependencies: Dict[str, str] = {}
    entrypoint: str = Field(..., description="entry point e.g. module:function")
    tarball_url: str = ""
    sha256: str = ""
    signature: str = ""
    publisher: str = ""


class PublishOut(_Base):
    ok: bool = True
    name: str
    version: str
    message: str = ""


class SearchOut(_Base):
    query: str
    total: int
    results: List[Dict[str, Any]] = []


class ScanOut(_Base):
    name: str
    version: str
    passed: bool
    severity: str
    findings: int
    report: Dict[str, Any] = {}


class HealthOut(_Base):
    status: str = "ok"
    version: str
    plugins: int = 0
