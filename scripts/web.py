"""JSON over HTTP with a generic User-Agent, plus a dated on-disk cache."""

import json
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

USER_AGENT = "deck-eval-script/0.1"


def request_json(url, body=None):
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def cached(path: Path, key, max_age_days, fetch, refresh=False):
    """Return cache[key] if younger than max_age_days, else fetch() and store it."""
    cache = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    entry = cache.get(key)
    now = datetime.now(timezone.utc)
    if entry and not refresh:
        fetched = datetime.fromisoformat(entry["fetched"])
        if now - fetched < timedelta(days=max_age_days):
            return entry["data"]
    data = fetch()
    cache[key] = {"fetched": now.isoformat(timespec="seconds"), "data": data}
    path.write_text(json.dumps(cache), encoding="utf-8")
    return data
