# -*- coding: utf-8 -*-
from plugforge.config import load_config


def test_defaults():
    cfg = load_config()
    assert "registry" in cfg
    assert cfg["security"]["fail_on"] == "critical"


def test_env_override(monkeypatch):
    monkeypatch.setenv("PLUGFORGE_LLM_PROVIDER", "openai")
    cfg = load_config()
    assert cfg["security"]["llm"]["provider"] == "openai"
