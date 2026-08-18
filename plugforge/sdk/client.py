# -*- coding: utf-8 -*-
"""Python SDK client (stdlib urllib; optional httpx)."""
from __future__ import annotations

import json
import urllib.request
from typing import Any, Dict, List, Optional


class PlugforgeClient:
    """Typed client for the plugforge API."""

    def __init__(self, base_url: str = "http://127.0.0.1:8000",
                 token: Optional[str] = None, timeout: int = 30):
        self.base_url = base_url.rstrip("/")
        self.token = token
        self.timeout = timeout

    def _request(self, method: str, path: str, body: Optional[dict] = None) -> Any:
        url = self.base_url + path
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(url, data=data, method=method)
        req.add_header("Accept", "application/json")
        if body is not None:
            req.add_header("Content-Type", "application/json")
        if self.token:
            req.add_header("Authorization", "Bearer " + self.token)
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def health(self) -> dict:
        return self._request("GET", "/healthz")

    def search(self, query: str = "", category: str = "",
               limit: int = 50) -> Dict:
        path = "/search?q=" + _q(query) + "&category=" + _q(category) +                "&limit=" + str(limit)
        return self._request("GET", path)

    def get_plugin(self, name: str) -> dict:
        return self._request("GET", "/plugins/" + name)

    def list_plugins(self) -> Dict:
        return self._request("GET", "/plugins")

    def publish(self, **kwargs) -> dict:
        return self._request("POST", "/publish", kwargs)

    def scan(self, source: str, name: str = "adhoc",
             version: str = "0.0.0") -> dict:
        return self._request("POST", "/scan",
                             {"source": source, "name": name, "version": version})

    def get_security(self, name: str) -> dict:
        return self._request("GET", "/plugins/" + name + "/security")


def _q(s: str) -> str:
    from urllib.parse import quote
    return quote(s, safe="")
