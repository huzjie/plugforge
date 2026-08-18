# -*- coding: utf-8 -*-
"""Example calculator plugin."""


def run(expr: str) -> float:
    return eval(expr, {"__builtins__": {}}, {})  # noqa: S307
