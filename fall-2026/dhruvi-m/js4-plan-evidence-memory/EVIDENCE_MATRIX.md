# Tool evidence matrix (Chapter 11)
Run: `out/2026-12-06T210439Z_LIVE/` (live, 2026-12-06). Every check below was run on all 32 candidates; per-posting results are in `out/2026-12-06T210439Z_LIVE/results.json` (`checks`).

| Claim the agent makes | Check that supports it | Failure the check catches | Why it fails differently from what made the claim |
|---|---|---|---|
| **Still live** | id is present in **today's** raw board response; for gone ones, a per-id GET to the board API | a posting remembered from an earlier day that has been taken down | the claim comes from my **memory** (an old run); the check is a **fresh lookup against the source** today |
| **New** | id absent from memory version 1 (`state/history/v1.json`) | re-announcing an old posting as new | the claim comes from today's list; the check compares against a **different, older record** |
| **Location is US** | lookup of the raw `location` field | a summary or model saying "US" when the source field says otherwise | it reads the **source field directly**, not a summary of it |
| **Sponsorship / work authorization** | quote search in the posting text (sponsor, visa, work authorization) | stating a sponsorship policy the posting never states | it needs a **quote**; no quote → "cannot tell", never a guess |
| **Pay** | quote search for a dollar range or "salary/compensation range" | inventing or misremembering pay | same: **quote or "cannot tell"** |
| **Summary numbers** | each number recomputed from the trace (`summary_check`) | "42 in the trace, 99 in the claim" | the summary is written by one step; the check **recounts from the raw trace**, not from the summary |

## Checks run (counts over 32 candidates)
| Claim | Result | Count |
|---|---|---|
| employer states something about sponsorship / work authorization | cannot tell | 32 |
| location is US | pass | 32 |
| new since last run | fail | 18 |
| new since last run | pass | 14 |
| pay is stated | cannot tell | 32 |
| still live | pass | 32 |

## The planted error
A copy of the run summary was saved with one number changed on purpose (label: `PLANTED ERROR (deliberate, for the check)`).
- Real summary → **PASS**
- Planted summary → **FAIL**: new_ids: summary says 99, trace says 217
Test: `tests/test_js4.py::TestChecks::test_C1_planted_number_caught`.

## Which checks are really independent (my decision)
- **Not independent:** for shortlisted postings, "still live" is checked against **today's list, the same list that produced the claim**, so it can only pass. And "location is US" uses **the same US pattern** the worker used on the same field, so if the pattern is wrong, claim and check are wrong together.
- **Independent:** the **per-id lookup** (a separate request to the board API for a single posting) is a different source from the list my memory came from; it returned **404** for the 5 Stripe postings memory still listed (MEMORY.md). The **summary check** is also independent of the summary, because it recounts from the raw trace, and it caught the planted "99 vs 217".
- Sponsorship and pay checks need a quote from the posting, so they can say "cannot tell", but they do not judge what the quote means.
