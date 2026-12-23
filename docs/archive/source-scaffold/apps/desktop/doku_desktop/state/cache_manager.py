"""
Cache Manager

Manages in-memory and persistent caching for the desktop application.
"""

import time
import json
from pathlib import Path
from typing import Any, Optional, Dict, Callable
from dataclasses import dataclass, field
from threading import Lock
from kivy import Logger


@dataclass
class CacheEntry:
    """Cache entry with metadata."""
    value: Any
    created_at: float = field(default_factory=time.time)
    expires_at: Optional[float] = None
    access_count: int = 0
    last_accessed: float = field(default_factory=time.time)
    tags: list = field(default_factory=list)

    def is_expired(self) -> bool:
        """Check if entry is expired."""
        if self.expires_at is None:
            return False
        return time.time() > self.expires_at

    def touch(self) -> None:
        """Update access metadata."""
        self.access_count += 1
        self.last_accessed = time.time()


class CacheManager:
    """
    Manages application caching.

    Features:
    - In-memory LRU cache with TTL
    - Tag-based invalidation
    - Persistent cache to disk
    - Size limits
    - Statistics
    """

    def __init__(
        self,
        max_size: int = 1000,
        default_ttl: int = 3600,  # 1 hour
        persist_dir: Optional[Path] = None,
    ):
        self._max_size = max_size
        self._default_ttl = default_ttl
        self._persist_dir = persist_dir or Path.home() / ".doku" / "cache"
        self._persist_dir.mkdir(parents=True, exist_ok=True)

        self._cache: Dict[str, CacheEntry] = {}
        self._lock = Lock()
        self._stats = {
            "hits": 0,
            "misses": 0,
            "evictions": 0,
            "sets": 0,
        }

        Logger.info("CacheManager: Initialized")

    def get(self, key: str, default: Any = None) -> Any:
        """Get value from cache."""
        with self._lock:
            entry = self._cache.get(key)

            if entry is None:
                self._stats["misses"] += 1
                return default

            if entry.is_expired():
                del self._cache[key]
                self._stats["misses"] += 1
                return default

            entry.touch()
            self._stats["hits"] += 1
            return entry.value

    def set(
        self,
        key: str,
        value: Any,
        ttl: Optional[int] = None,
        tags: list = None,
    ) -> None:
        """Set value in cache."""
        with self._lock:
            # Evict if at capacity
            if len(self._cache) >= self._max_size and key not in self._cache:
                self._evict_lru()

            expires_at = None
            if ttl is not None:
                expires_at = time.time() + ttl
            elif self._default_ttl > 0:
                expires_at = time.time() + self._default_ttl

            entry = CacheEntry(
                value=value,
                expires_at=expires_at,
                tags=tags or [],
            )
            self._cache[key] = entry
            self._stats["sets"] += 1

    def delete(self, key: str) -> bool:
        """Delete value from cache."""
        with self._lock:
            if key in self._cache:
                del self._cache[key]
                return True
            return False

    def clear(self) -> None:
        """Clear all cache entries."""
        with self._lock:
            self._cache.clear()
            self._stats = {"hits": 0, "misses": 0, "evictions": 0, "sets": 0}

    def invalidate_by_tag(self, tag: str) -> int:
        """Invalidate all entries with a specific tag."""
        with self._lock:
            keys_to_delete = [
                key for key, entry in self._cache.items()
                if tag in entry.tags
            ]
            for key in keys_to_delete:
                del self._cache[key]
            Logger.debug(f"CacheManager: Invalidated {len(keys_to_delete)} entries with tag '{tag}'")
            return len(keys_to_delete)

    def invalidate_pattern(self, pattern: str) -> int:
        """Invalidate entries matching a key pattern (simple prefix match)."""
        with self._lock:
            keys_to_delete = [
                key for key in self._cache.keys()
                if key.startswith(pattern)
            ]
            for key in keys_to_delete:
                del self._cache[key]
            return len(keys_to_delete)

    def _evict_lru(self) -> None:
        """Evict least recently used entry."""
        if not self._cache:
            return

        # Find LRU entry
        lru_key = min(self._cache.keys(), key=lambda k: self._cache[k].last_accessed)
        del self._cache[lru_key]
        self._stats["evictions"] += 1

    def cleanup_expired(self) -> int:
        """Remove all expired entries."""
        with self._lock:
            expired_keys = [
                key for key, entry in self._cache.items()
                if entry.is_expired()
            ]
            for key in expired_keys:
                del self._cache[key]
            return len(expired_keys)

    def get_or_set(
        self,
        key: str,
        factory: Callable[[], Any],
        ttl: Optional[int] = None,
        tags: list = None,
    ) -> Any:
        """Get value or compute and cache it."""
        value = self.get(key)
        if value is not None:
            return value

        value = factory()
        self.set(key, value, ttl, tags)
        return value

    async def aget_or_set(
        self,
        key: str,
        factory: Callable[[], Any],
        ttl: Optional[int] = None,
        tags: list = None,
    ) -> Any:
        """Async get or set."""
        value = self.get(key)
        if value is not None:
            return value

        # For async factory, we need to run it
        import asyncio
        value = await asyncio.get_event_loop().run_in_executor(None, factory)
        self.set(key, value, ttl, tags)
        return value

    def get_stats(self) -> Dict[str, Any]:
        """Get cache statistics."""
        with self._lock:
            total = self._stats["hits"] + self._stats["misses"]
            hit_rate = self._stats["hits"] / total if total > 0 else 0
            return {
                **self._stats,
                "size": len(self._cache),
                "max_size": self._max_size,
                "hit_rate": hit_rate,
            }

    def persist(self) -> bool:
        """Persist cache to disk."""
        try:
            # Only persist non-expired entries
            data = {}
            for key, entry in self._cache.items():
                if not entry.is_expired():
                    data[key] = {
                        "value": entry.value,
                        "created_at": entry.created_at,
                        "expires_at": entry.expires_at,
                        "tags": entry.tags,
                    }

            cache_file = self._persist_dir / "cache.json"
            with open(cache_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)

            Logger.debug(f"CacheManager: Persisted {len(data)} entries")
            return True
        except Exception as e:
            Logger.error(f"CacheManager: Failed to persist: {e}")
            return False

    def load(self) -> bool:
        """Load cache from disk."""
        try:
            cache_file = self._persist_dir / "cache.json"
            if not cache_file.exists():
                return False

            with open(cache_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            loaded = 0
            for key, entry_data in data.items():
                expires_at = entry_data.get("expires_at")
                if expires_at and time.time() > expires_at:
                    continue  # Skip expired

                entry = CacheEntry(
                    value=entry_data["value"],
                    created_at=entry_data.get("created_at", time.time()),
                    expires_at=expires_at,
                    tags=entry_data.get("tags", []),
                )
                self._cache[key] = entry
                loaded += 1

            Logger.info(f"CacheManager: Loaded {loaded} entries from disk")
            return True
        except Exception as e:
            Logger.error(f"CacheManager: Failed to load: {e}")
            return False


# Global cache manager instance
cache_manager = CacheManager()