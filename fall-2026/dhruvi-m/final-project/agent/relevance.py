"""Relevance = my JS3 filter v2, reused unchanged (agent/js3_filter.py, config/filter_v2.json, copied from JS3)."""
import json
from pathlib import Path

import js3_filter

CFG = json.loads((Path(__file__).resolve().parent.parent / "config" / "filter_v2.json").read_text())


def judge(p):
    return js3_filter.judge(p, CFG)            # {"verdict": relevant / rejected / cannot_tell, "reasons": [...]}


def location_us(loc):
    return js3_filter.location_is_us(loc, extra=tuple(x.lower() for x in CFG.get("extra_us_places", [])))
