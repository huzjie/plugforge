# -*- coding: utf-8 -*-
"""Logging setup (stdlib only)."""
from __future__ import annotations

import logging
import sys
from typing import Optional

_DEFAULT_FORMAT = "%(asctime)s %(levelname)s [%(name)s] %(message)s"

_configured = False


def get_logger(name: str = "plugforge") -> logging.Logger:
    return logging.getLogger(name)


def setup_logging(level: str = "INFO", fmt: Optional[str] = None,
                  stream=None) -> logging.Logger:
    """Configure root logging once."""
    global _configured
    logger = logging.getLogger("plugforge")
    if not _configured:
        handler = logging.StreamHandler(stream or sys.stderr)
        handler.setFormatter(logging.Formatter(fmt or _DEFAULT_FORMAT))
        logger.addHandler(handler)
        logger.setLevel(getattr(logging, level.upper(), logging.INFO))
        logger.propagate = False
        _configured = True
    return logger
