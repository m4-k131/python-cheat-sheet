import hashlib
from functools import lru_cache

import cachetools


# --- SHA256 file hash ---
def file_sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            h.update(chunk)
    return h.hexdigest()


# --- lru_cache ---
@lru_cache(maxsize=256)
def expensive(n: int) -> int:
    return n * n


# --- LRUCache (third-party, unbounded-ish) ---
path_cache: cachetools.LRUCache[str, bytes] = cachetools.LRUCache(maxsize=10000)
