"""Check that every relative link in the packet points to a file that exists (a link is a claim)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
bad, n = [], 0
for md in [ROOT / "README.md", ROOT / "SOURCES.md", ROOT / "FRICTIONAL.md", ROOT / "STRANGER-RUN.md", *sorted((ROOT / "docs").glob("*.md"))]:
    if not md.exists():
        continue
    for target in re.findall(r"\]\(([^)]+)\)", md.read_text()):
        if target.startswith("http"):
            continue
        n += 1
        path = target.split("#")[0]
        if path and not (md.parent / path).resolve().exists():
            bad.append(f"{md.relative_to(ROOT)} -> {target}")
print(f"checked {n} links; broken: {len(bad)}")
for b in bad:
    print("  BROKEN:", b)
sys.exit(1 if bad else 0)
