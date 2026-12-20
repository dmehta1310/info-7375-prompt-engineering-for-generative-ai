# 04 · Plan
Dhruvi Mehta · written 2026-12-19

*How this was written: the two "My reasoning" answers are mine (Claude asked, I answered, grammar fixed only). The step table, the evidence on each edge, and the stop list describe what `agent/radar.py` does; Claude added them as facts about the code.*

## Steps, in order (as run on 2026-12-19, `out/2026-12-19T203822Z_LIVE/trace.json`)
| # | Step | Input → output | Evidence handed to the next step (testable) |
|---|---|---|---|
| 1 | CPT timeline check (my `timeline_gate.py`) | persona dates → pass / fail | `result` is "pass", else the run stops here |
| 2 | Collect the 3 boards | allow-listed GET → `out/<run>/raw/<board>.json` | each board's HTTP status is in `trace.json`; only HTTP 200 boards count |
| 3 | Compare with memory | `state/seen.json` → new / gone lists | "gone" only for boards that answered 200; a failed board's jobs stay in memory unchanged |
| 4 | Filter (my JS3 filter v2) | postings → candidates | every candidate came from a raw file of this run |
| 5 | Liveness | per-posting GET → HTTP code | `liveness_http` and its source are stored for every job |
| 6 | Sponsorship (my name rule) | company → MATCH / UNSURE / NO RECORD | every result names its source row or "no record in this dataset" |
| 7 | Gate decides (my contract) | job → READY / NOT_YET / SOMEONE_ELSE / NO | decision recomputable from the stored fields |
| 8 | Save memory | new memory version | version number goes up by 1; stale writes rejected |
| 9 | A person reviews ≤10 jobs and approves | name + fingerprint → approval record | fingerprint must equal the batch's SHA-256; expires after 3 days |

**Dependencies:** 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 (one straight line, no cycles). Steps 5–7 repeat for each candidate.

**My reasoning on the order:** liveness should come before sponsorship because if the job is gone, it does not make sense; it's a loss of effort and time.

## Stop and refusal paths (from the code)
| Stop | What the agent does |
|---|---|
| Budget used up (60 requests or 120 seconds, `config/budget.json`) | stops and records "budget used up" in the trace |
| CPT check fails | stops at step 1; collects nothing |
| All candidates checked | normal finish (how the 2026-12-19 run ended) |

Refusals (a job is held back, not dropped): a 404 or a failed board → NOT_YET; outside the US → NO; an unsure company name → SOMEONE_ELSE. The stop is never "the model said it was done": there is no model in the loop.

**My reasoning on the most important stop:** the stop that matters most to me is when the CPT check fails, because that's the most important and relevant.
