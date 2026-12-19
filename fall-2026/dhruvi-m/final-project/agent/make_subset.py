"""Build data/sponsor_subset.csv from the course's 80 Days to Stay CSV (run once, by me).

Keeps ONLY the sponsorship-number columns (no officer, director, phone or address columns) and ONLY rows whose
first name-word is one of my three companies' first words, so the lookup can see look-alikes (e.g. LINEARB INC).
  python3 agent/make_subset.py ~/Documents/the-reallocation-engine/data/80-days-to-stay/80-days-csv/mapped_student_employment_targets_v3.csv
"""
import csv
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sponsor import KEEP, SUBSET, words  # noqa: E402

FIRST_WORDS = {"stripe", "palantir", "linear"}
src = Path(sys.argv[1]).expanduser()
n_all, kept = 0, []
with open(src, newline="", encoding="utf-8") as f:
    r = csv.reader(f)
    header = next(r)
    idx = [header.index(c) for c in KEEP]
    for row in r:
        n_all += 1
        if len(row) > max(idx):
            w = words(row[idx[0]])
            if w and w[0] in FIRST_WORDS:
                kept.append([row[i] for i in idx])
SUBSET.parent.mkdir(exist_ok=True)
with open(SUBSET, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(KEEP)
    w.writerows(kept)
meta = {"source_file": "the-reallocation-engine/data/80-days-to-stay/80-days-csv/mapped_student_employment_targets_v3.csv",
        "rows_in_source": n_all, "rows_kept": len(kept), "columns_kept": KEEP,
        "columns_never_copied": [c for c in header if c not in KEEP], "built": date.today().isoformat()}
(SUBSET.parent / "sponsor_subset_provenance.json").write_text(json.dumps(meta, indent=1))
print(f"kept {len(kept)} of {n_all} rows; columns {KEEP}")
for row in kept:
    print("  ", row[0])
