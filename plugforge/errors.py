# -*- coding: utf-8 -*-
"""Unified exception hierarchy for plugforge."""


class PlugforgeError(Exception):
    """Base error."""


class ConfigError(PlugforgeError):
    """Configuration loading / validation error."""


class RegistryError(PlugforgeError):
    """Registry operation error."""


class NotFoundError(RegistryError):
    """Plugin / release not found."""


class VersionConflictError(RegistryError):
    """SemVer conflict / unsatisfiable range."""


class SecurityError(PlugforgeError):
    """Security scan / verification failure."""


class SignatureError(SecurityError):
    """Signature verification failure."""


class DependencyError(PlugforgeError):
    """Dependency resolution failure (cycle / missing)."""


class InstallError(PlugforgeError):
    """Install / download failure."""


class PolicyError(PlugforgeError):
    """Policy engine denial."""


class NetworkError(PlugforgeError):
    """Network transport failure."""


class ApiError(PlugforgeError):
    """API layer error."""
