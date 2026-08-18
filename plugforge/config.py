# -*- coding: utf-8 -*-
"""Configuration loading. Supports YAML (if pyyaml installed) and JSON.

Priority: explicit ``--config`` path > ``config.yaml`` > ``config.example.yaml``
> built-in defaults. The core is designed to run with zero configuration.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Dict, Optional

from .errors import ConfigError

DEFAULTS: Dict[str, Any] = {
    "registry": {"url": "", "namespace": "default"},
    "store": {"path": "~/.plugforge"},
    "security": {
        "scan_on_install": True,
        "rules_dir": "",
        "fail_on": "critical",
        "llm": {"provider": "mock", "model": "", "api_key": ""},
    },
    "signature": {"key_path": "~/.plugforge/keys"},
    "installer": {"concurrency": 4, "timeout": 120, "cache_dir": "~/.plugforge/cache"},
    "policy": {"allow_unknown_license": True, "deny_network": False},
    "api": {"host": "127.0.0.1", "port": 8000, "auth_token": ""},
    "logging": {"level": "INFO"},
}


def _deep_merge(base: dict, override: dict) -> dict:
    out = dict(base)
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def _load_yaml(path: Path) -> dict:
    try:
        import yaml  # type: ignore
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
    except ImportError:
        raise ConfigError(
            f"'{path}' is a YAML file but PyYAML is not installed; "
            f"install with: pip install pyyaml"
        )
    if not isinstance(data, dict):
        raise ConfigError(f"config '{path}' must be a mapping")
    return data


def _load_json(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ConfigError(f"config '{path}' must be an object")
    return data


def _parse_file(path: Path) -> dict:
    suffix = path.suffix.lower()
    if suffix in (".yaml", ".yml"):
        return _load_yaml(path)
    if suffix == ".json":
        return _load_json(path)
    raise ConfigError(f"unsupported config format: {suffix}")


def _candidate_paths(explicit: Optional[str]) -> list:
    cands = []
    if explicit:
        cands.append(Path(explicit))
    cands += [Path("config.yaml"), Path("config.example.yaml")]
    return cands


def load_config(explicit: Optional[str] = None) -> Dict[str, Any]:
    """Load configuration, merging over defaults. Never raises if none found."""
    cfg: Dict[str, Any] = dict(DEFAULTS)
    loaded = False
    for cand in _candidate_paths(explicit):
        if cand.is_file():
            override = _parse_file(cand)
            cfg = _deep_merge(cfg, override)
            loaded = True
            break
    # environment overrides (highest priority)
    _apply_env(cfg)
    cfg["_loaded"] = loaded
    return cfg


def _apply_env(cfg: Dict[str, Any]) -> None:
    if os.environ.get("PLUGFORGE_REGISTRY_URL"):
        cfg["registry"]["url"] = os.environ["PLUGFORGE_REGISTRY_URL"]
    if os.environ.get("PLUGFORGE_STORE"):
        cfg["store"]["path"] = os.environ["PLUGFORGE_STORE"]
    if os.environ.get("PLUGFORGE_LLM_PROVIDER"):
        cfg["security"]["llm"]["provider"] = os.environ["PLUGFORGE_LLM_PROVIDER"]
    if os.environ.get("PLUGFORGE_LLM_API_KEY"):
        cfg["security"]["llm"]["api_key"] = os.environ["PLUGFORGE_LLM_API_KEY"]
    if os.environ.get("PLUGFORGE_API_TOKEN"):
        cfg["api"]["auth_token"] = os.environ["PLUGFORGE_API_TOKEN"]
