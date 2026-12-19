"""Sponsorship lookup with MY name-matching rule (docs/01-brief.md, "Name matching").

Rule: legal endings like INC are ignored. If the whole remaining name matches -> MATCH.
If only the first word matches -> UNSURE (the student should check with a real person).
Nothing -> NO_RECORD_IN_DATASET (never "does not sponsor").
Only the sponsorship number columns are ever read; officer and director names are never read.
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUBSET = ROOT / "data" / "sponsor_subset.csv"
KEEP = ["company_name", "Total Approvals", "Total Denials", "Approval_Rate"]   # the ONLY columns ever read
LEGAL = {"inc", "incorporated", "llc", "ltd", "corp", "corporation", "co", "company", "plc", "lp", "llp"}


def words(name):
    ws = re.findall(r"[a-z0-9]+", (name or "").lower())
    while ws and ws[-1] in LEGAL:
        ws.pop()
    return ws


def load(path=SUBSET):
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.reader(f)
        header = next(r)
        idx = {c: header.index(c) for c in KEEP}
        return [{c: row[i] for c, i in idx.items()} for row in r if len(row) > max(idx.values())]


def lookup(company, rows):
    """My rule. Returns a labeled result; the source is always named."""
    target = words(company)
    if not target:
        return {"result": "NO_RECORD_IN_DATASET", "company_asked": company, "source": SUBSET.name}
    full, first = [], []
    for row in rows:
        w = words(row["company_name"])
        if w == target:
            full.append(row)
        elif w and w[0] == target[0]:
            first.append(row)
    if len(full) == 1:
        r = full[0]
        return {"result": "MATCH", "company_asked": company, "matched_row": r["company_name"],
                "approvals": r["Total Approvals"], "denials": r["Total Denials"], "approval_rate": r["Approval_Rate"],
                "source": f"{SUBSET.name} (80 Days to Stay sample, a historical subset)"}
    if full or first:
        return {"result": "UNSURE", "company_asked": company,
                "candidates": [r["company_name"] for r in (full + first)][:5],
                "say": "Only part of the name matches (or several rows do). Check with a real person before relying on this.",
                "source": SUBSET.name}
    return {"result": "NO_RECORD_IN_DATASET", "company_asked": company,
            "say": "No record in this dataset. This does NOT mean the company never sponsors.", "source": SUBSET.name}


def old_exact_rule(company, rows):
    """The ORIGINAL rule from my Reallocation Engine build_roles_json.py: strip non-alphanumerics, exact match.
    Kept only so the controlled failure can be triggered on purpose."""
    norm = lambda s: "".join(ch for ch in (s or "").lower() if ch.isalnum())
    hit = [r for r in rows if norm(r["company_name"]) == norm(company)]
    return {"result": "MATCH" if hit else "NO_RECORD_IN_DATASET", "company_asked": company, "rule": "old exact match"}
