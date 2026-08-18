# -*- coding: utf-8 -*-
"""Minimal example plugin."""


def greet(name: str = "world") -> str:
    return "Hello, " + name + "!"
