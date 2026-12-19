"""The controlled failure from my premortem (docs/06-premortem.md, committed before any code).

  python3 agent/controlled_failure.py trigger                 run the OLD rule; my hand-made list is the independent check
  python3 agent/controlled_failure.py recover --reviewed-by NAME   switch to my rule; recovery counts only after a person reviews
Writes evidence/controlled_failure.json.
"""
import argparse
import csv
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sponsor  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "evidence" / "controlled_failure.json"


def compare(rule_name, fn):
    rows = sponsor.load()
    res = []
    for r in csv.DictReader(open(ROOT / "data" / "hand_name_list.csv", encoding="utf-8")):
        got = fn(r["asked_name"], rows)["result"]
        res.append({"asked_name": r["asked_name"], "my_list_expects": r["expected_result"], "rule_says": got,
                    "disagree": got != r["expected_result"]})
    flagged = [x for x in res if x["disagree"]]
    return {"rule": rule_name, "at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "results": res,
            "independent_check": "my hand-made list (data/hand_name_list.csv), made by looking at the CSV myself",
            "flagged": len(flagged)}


ap = argparse.ArgumentParser()
ap.add_argument("step", choices=["trigger", "recover"])
ap.add_argument("--reviewed-by")
a = ap.parse_args()
rec = json.loads(OUT.read_text()) if OUT.exists() else {"prediction": "docs/06-premortem.md (commit cef205b, 2026-12-17)"}
if a.step == "trigger":
    rec["trigger"] = compare("OLD exact-match rule (Reallocation Engine build_roles_json.py)", sponsor.old_exact_rule)
    t = rec["trigger"]
    print(f"TRIGGER: old rule; my hand-made list flagged {t['flagged']} disagreement(s)")
else:
    rec["recovery"] = compare("MY rule (docs/01-brief.md: ignore INC; first word must match; unsure if only that)", sponsor.lookup)
    rec["recovery"]["reviewed_by"] = a.reviewed_by or None
    rec["recovery"]["status"] = "recovered and reviewed" if a.reviewed_by else "awaiting a person's review"
    print(f"RECOVERY: my rule; flagged {rec['recovery']['flagged']}; status: {rec['recovery']['status']}")
for x in rec[a.step if a.step == "trigger" else "recovery"]["results"]:
    print(f"   {'XX' if x['disagree'] else 'OK'}  {x['asked_name']:28} my list: {x['my_list_expects']:22} rule: {x['rule_says']}")
OUT.parent.mkdir(exist_ok=True)
OUT.write_text(json.dumps(rec, indent=1))
