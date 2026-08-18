# -*- coding: utf-8 -*-
"""Download plugin archives (stdlib urllib, with retry)."""
from __future__ import annotations

import time
import urllib.request
from pathlib import Path
from typing import Optional

from ..errors import NetworkError


class Downloader:
    def __init__(self, timeout: int = 120, retries: int = 3):
        self.timeout = timeout
        self.retries = retries

    def download(self, url: str, dest: Path) -> Path:
        last = None
        for attempt in range(self.retries):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "plugforge"})
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(resp.read())
                return dest
            except Exception as e:  # noqa: BLE001
                last = e
                time.sleep(min(2 ** attempt, 10))
        raise NetworkError("download failed for " + url + ": " + str(last))

    def download_to(self, url: str, dest_dir: Path, filename: Optional[str] = None) -> Path:
        name = filename or url.rstrip("/").split("/")[-1] or "download"
        return self.download(url, dest_dir / name)
