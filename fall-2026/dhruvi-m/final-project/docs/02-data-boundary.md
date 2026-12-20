# 02 · Data boundary
Dhruvi Mehta · written 2026-12-19

*How this was written: Claude asked me one question at a time and explained the labels; the labels and decisions are mine. Claude only fixed grammar and layout. Lines marked "Note" are facts Claude added, labeled as such.*

## Every source, labeled
| Source | Where it is | My label |
|---|---|---|
| Job postings (Stripe / Greenhouse, Palantir / Lever, Linear / Ashby public board APIs) | fetched live; saved in `out/<run>/raw/` | public |
| Sponsor CSV (80 Days to Stay), trimmed to company name + approval numbers | `data/sponsor_subset.csv` (built by `agent/make_subset.py`; see `data/sponsor_subset_provenance.json`) | internal |
| Priya Nair persona (CPT end date 2027-05-15) | `config/persona.json` | synthetic |
| My hand labels: 69 JS3 verdicts, my 4-name list, my 10 browser checks | `data/labels/`, `data/hand_name_list.csv`, `data/liveness_by_hand.csv` | personal |
| Saved runs and memory (copies of public postings) | `out/`, `state/` | public (I first said personal, then changed it after checking that the files contain only public postings) |
| My real CPT situation | **not in this project** | personal, **not used**: I checked on 2026-12-19 that the agent reads only `config/persona.json` (fictional Priya) and that my old WORKED-RUN.md is not in this folder |

## Retention and deletion
Keep the saved runs and my hand labels until grading is done, then remove them from GitHub.

*Note: deleting a file in a new commit leaves old copies in the Git history; fully removing them means rewriting the history or deleting the repository.*

## People
- **Consent:** no real person's data is used. The officer and director names in the full CSV are never read (only the company name and approval numbers are copied; test `test_S5_officer_and_director_names_are_never_read`), Priya is made up, and the only real person's input is my own labels.
- **Contesting a result:** every result shows its source (for example, "matched row: STRIPE INC, from the 80 Days to Stay sample"), so a company or person can point to exactly which row is wrong, and they can email me (my Northeastern email, listed in the README).
