# -*- coding: utf-8 -*-
"""Core domain models (dataclasses, stdlib only)."""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from ..utils.semver import SemVer


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class Publisher:
    """A plugin publisher identity."""
    name: str
    email: str = ""
    public_key: str = ""          # base64 Ed25519 public key
    url: str = ""
    verified: bool = False
    created_at: str = field(default_factory=_now)


@dataclass
class PluginMetadata:
    """Metadata for a plugin (the registry's unit of record)."""
    name: str                     # normalized: [a-z][a-z0-9-_]{1,63}
    version: str                  # SemVer string
    description: str = ""
    author: str = ""
    license: str = "Apache-2.0"
    homepage: str = ""
    repository: str = ""
    keywords: List[str] = field(default_factory=list)
    category: str = "general"
    tags: List[str] = field(default_factory=list)
    platforms: List[str] = field(default_factory=lambda: ["harness", "generic"])
    dependencies: Dict[str, str] = field(default_factory=dict)  # name -> range
    entrypoint: str = ""          # e.g. "module:function" or "main.js"
    runtime: Dict[str, Any] = field(default_factory=dict)
    manifest: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "PluginMetadata":
        known = {f for f in cls.__dataclass_fields__}
        kwargs = {k: v for k, v in data.items() if k in known}
        return cls(**kwargs)

    @property
    def semver(self) -> SemVer:
        return SemVer.parse(self.version)


@dataclass
class Release:
    """A published release of a plugin."""
    name: str
    version: str
    sha256: str = ""              # content digest
    tarball_url: str = ""
    size_bytes: int = 0
    publisher: str = ""           # publisher name
    signature: str = ""           # base64 signature of manifest
    published_at: str = field(default_factory=_now)
    changelog: str = ""
    meta: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Release":
        known = {f for f in cls.__dataclass_fields__}
        return cls(**{k: v for k, v in data.items() if k in known})


@dataclass
class PluginPackage:
    """A plugin package bundle (metadata + releases + security verdict)."""
    metadata: PluginMetadata
    releases: List[Release] = field(default_factory=list)
    security: Optional["SecurityReport"] = None

    def latest_release(self) -> Optional[Release]:
        if not self.releases:
            return None
        return max(self.releases, key=lambda r: SemVer.parse(r.version))

    def to_dict(self) -> dict:
        return {
            "metadata": self.metadata.to_dict(),
            "releases": [r.to_dict() for r in self.releases],
            "security": self.security.to_dict() if self.security else None,
        }


@dataclass
class SecurityReport:
    """Result of a security scan."""
    name: str
    version: str
    passed: bool
    severity: str = "none"        # none|info|low|medium|high|critical
    findings: List[dict] = field(default_factory=list)
    cvss_score: float = 0.0
    cwe_ids: List[str] = field(default_factory=list)
    sbom: Dict[str, Any] = field(default_factory=dict)
    scanned_at: str = field(default_factory=_now)
    scanner_version: str = ""

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "SecurityReport":
        known = {f for f in cls.__dataclass_fields__}
        return cls(**{k: v for k, v in data.items() if k in known})


@dataclass
class SearchQuery:
    """A search query over the plugin index."""
    text: str = ""
    category: str = ""
    tags: List[str] = field(default_factory=list)
    license: str = ""
    author: str = ""
    platform: str = ""
    min_security: str = ""        # minimum security severity allowed
    sort: str = "relevance"       # relevance|downloads|updated|name
    limit: int = 50
    offset: int = 0


@dataclass
class InstallResult:
    """Result of installing a plugin."""
    name: str
    version: str
    path: str
    success: bool
    message: str = ""
    deps_installed: List[str] = field(default_factory=list)
    seconds: float = 0.0
