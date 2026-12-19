# 09 · Audit note
Dhruvi Mehta

## 1. My prediction (written and committed 2026-12-19, BEFORE any review)
*I picked these two from a list of areas Claude named; the choice is mine.*
- **Linear has no per-job liveness check** (its board has no per-job link), so "live" just means "listed today".
- **The sponsor data is a historical sample** with only 3 matching rows.

*(Sections below are added after the review.)*

## 2. The review (2026-12-19, after my prediction was committed)
**Reviewer:** Claude, in my tutoring chat. **Limit:** Claude also helped build this project, so it is not an independent reviewer; it reviewed by reading my files and run outputs. **The judgments (genuine / false positive) are mine.**

| # | Finding | Evidence | My judgment |
|---|---|---|---|
| 1 | Linear "live" only means "listed today," not a separate per-job check | `agent/boards.py`: Ashby has no per-job endpoint | false positive |
| 2 | The sponsor data's date range is never shown, though my October pitch promised it | report says "historical subset," no years | genuine |
| 3 | All 10 browser checks were open, so liveness was never tested on a closed live job | `data/liveness_by_hand.csv` | genuine |
| 4 | Two READY jobs are not data-analyst jobs ("Analyst Relations Senior Manager", "Manager, Marketing Analytics"); they passed only on the word "Analyst"/"Analytics" | first live run, review list #2 and #9 | genuine |
| 5 | All 14 Palantir jobs went to SOMEONE_ELSE, so the student gets no sponsorship information for Palantir (the rule works as I designed it) | first live run | genuine |
| 6 | A "yes" lasts 3 days, but jobs can close within hours | my gate contract; 364 jobs gone in about 2 weeks | genuine |

**Prediction vs. review:** my prediction overlapped with findings 1 and 2; the review found 4 things I did not predict (3, 4, 5, 6).

## 3. Failed cases (from `evidence/eval.json`)
- **Relevance on my held-out labels: 31/35 (89%), which misses my own 9/10 pass mark.**
- Finding 3: the liveness check met 10/10, but only on open jobs.
- Finding 4: false-friend titles reached READY.

## 4. Gap Account: what a reviewer of this kind could never reach
*I picked these from a list of limits Claude described; the choice is mine.*
- Knowing what Priya (or a real international student) would actually want.
- Knowing whether a company's sponsorship has changed this year.
