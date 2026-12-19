"""Versioned memory (from JS4): every write says which version it was based on; stale writes are rejected."""
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class StaleWrite(Exception):
    pass


def read(path="state/seen.json"):
    p = ROOT / path
    return json.loads(p.read_text()) if p.exists() else {"version": 0, "postings": {}}


def write(new, base_version, path="state/seen.json"):
    cur = read(path)
    if base_version != cur["version"]:
        raise StaleWrite(f"stale write rejected: based on version {base_version}, current is {cur['version']}")
    new = dict(new, version=base_version + 1, written_at=datetime.now(timezone.utc).isoformat(timespec="seconds"))
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(new, indent=1))
    h = p.parent / "history"
    h.mkdir(exist_ok=True)
    (h / f"v{new['version']}.json").write_text(json.dumps(new, indent=1))
    return new["version"]
