"""Thin HTTP client for total-recall daemon API."""

import json
import os
from pathlib import Path
from typing import Any

# Use environment variable or default to localhost
DAEMON_URL = os.environ.get("TOTAL_RECALL_URL", "http://127.0.0.1:7899")


class DaemonError(Exception):
    """Error communicating with daemon."""
    pass


def _request(method: str, path: str, body: dict = None) -> dict:
    """Make HTTP request to daemon."""
    import urllib.request
    import urllib.error

    url = f"{DAEMON_URL}{path}"
    data = json.dumps(body).encode() if body else None
    headers = {"Content-Type": "application/json"} if body else {}

    req = urllib.request.Request(url, data=data, headers=headers, method=method)

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.URLError as e:
        raise DaemonError(f"Cannot connect to daemon at {url}: {e}") from e
    except urllib.error.HTTPError as e:
        raise DaemonError(f"Daemon error: {e.code} {e.reason}") from e


def search(query: str, limit: int = 10, since: str = None, until: str = None) -> dict:
    """Search past conversations."""
    params = {"query": query, "limit": limit}
    if since:
        params["since"] = since
    if until:
        params["until"] = until
    return _request("POST", "/search", params)


def stats() -> dict:
    """Get database statistics."""
    return _request("GET", "/stats")


def topics(limit: int = 50) -> dict:
    """List indexed topics."""
    return _request("GET", f"/topics?limit={limit}")


def backfill(session: str = None, all_sessions: bool = False) -> dict:
    """Trigger backfill indexing."""
    params = {}
    if session:
        params["session"] = session
    if all_sessions:
        params["all"] = True
    return _request("POST", "/backfill", params)


def health() -> dict:
    """Check daemon health."""
    return _request("GET", "/health")


def status() -> dict:
    """Get daemon status."""
    return _request("GET", "/status")
