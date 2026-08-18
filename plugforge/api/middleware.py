# -*- coding: utf-8 -*-
"""ASGI middleware: request logging + basic rate limiting."""
from __future__ import annotations

import time
from collections import defaultdict


class RateLimitMiddleware:
    """Simple per-IP token-bucket rate limiter (no persistence)."""

    def __init__(self, app, limit: int = 60, window: int = 60):
        self.app = app
        self.limit = limit
        self.window = window
        self._hits = defaultdict(list)

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        client = scope.get("client", ("?", 0))[0]
        now = time.time()
        self._hits[client] = [t for t in self._hits[client] if now - t < self.window]
        if len(self._hits[client]) >= self.limit:
            from urllib.parse import quote
            body = (b'{"detail":"rate limit exceeded"}')
            await self._send_json(send, 429, body)
            return
        self._hits[client].append(now)
        await self.app(scope, receive, send)

    @staticmethod
    async def _send_json(send, status: int, body: bytes):
        await send({"type": "http.response.start", "status": status,
                    "headers": [(b"content-type", b"application/json")]})
        await send({"type": "http.response.body", "body": body})
