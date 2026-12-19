# 07 · Evidence
Commands and observed results, separated by kind. Dates are 2026-12-19 unless noted. *(Assembled by Claude from the saved outputs; every number links to a file.)*

## Human observation (by me)
| What | Result | File |
|---|---|---|
| I looked at the 3 sponsor rows and wrote the correct answer for 4 names | Stripe MATCH, "Stripe, Inc." MATCH, Palantir UNSURE, Linear UNSURE | `data/hand_name_list.csv` |
| I opened 10 shortlisted job pages in my browser | 10/10 open | `data/liveness_by_hand.csv` |
| I judged 69 postings in JS3 (dev/held-out split made before tuning) | used for part A of the evaluation | `data/labels/` |
| I judged the 6 review findings | 1 false positive, 5 genuine | `docs/09-audit-note.md` |

## Fixture / test output (code run on fixed inputs)
| Command | Result | File |
|---|---|---|
| my test before any gate code existed | FAILED (errors=1), as intended | `evidence/my_test_before_code.txt` |
| `PYTHONPATH=agent python3 -m unittest discover -s tests -v` | 18 tests OK | `evidence/tests_after_code.txt` |
| `python3 agent/evaluate.py` part D | 11/11 deliberate failure cases behaved as expected (F4, F9, F10, F11 are SEEDED inputs; the rest use real postings or the real CSV) | `evidence/eval.json` |

## Live output (real public data)
| Command | Result | File |
|---|---|---|
| `python3 agent/radar.py run` | 3 boards HTTP 200; 128 new, 364 gone vs memory of 2026-12-06; 29 on shortlist (15 READY, 14 SOMEONE_ELSE); 32/60 requests; stopped: all candidates checked | `out/2026-12-19T203822Z_LIVE/trace.json`, `shortlist.json` |
| `python3 agent/controlled_failure.py trigger` then `recover --reviewed-by "Dhruvi Mehta"` | old rule: 3 disagreements with my list; my rule: 0; recovered and reviewed | `evidence/controlled_failure.json` |
| `python3 agent/evaluate.py` parts A–C | held-out 31/35 (misses my 9/10 mark), dev 32/34; names 4/4; liveness 10/10 | `evidence/eval.json` |

## Model output
There is **no model in the agent's loop**. The only model output is Claude's review of the project (2026-12-19, in my tutoring chat), recorded in `docs/09-audit-note.md`.

## Code inspection
The facts about the code in `docs/03-action-surface.md` and `docs/04-plan.md` (where rules are enforced) were added by Claude from the code; I did not read every line (sign-off, Not checked #3).

## What the sample can and cannot show
- 35 held-out labels from 69 postings judged by one person (me) on one day: enough to see the filter misses my pass mark, not enough to estimate its accuracy on all postings.
- The liveness check was compared on 10 jobs, all open: it shows no false "closed" calls, but cannot show it catches closed jobs.
- The name rule was compared on 4 names from 3 companies: it shows my rule matches my own judgment on these names only.
