# PLAN.md: the search run, planned before it runs (v1)
Author: Dhruvi Mehta · Persona: Priya Nair (fictional; data analyst, 2 years' experience, US-based)
Started from: my JS3 agent (`../js3-filter-tool-score/`) and my JS2 collector rules and saved run from 2026-11-09 (`../js2-loop-tools-diff/`).
Status: **v1, written before any JS4 code or run.** Review and changes are logged at the bottom, never edited in place.

## Steps
| # | Step | Inputs | Outputs | Permissions |
|---|---|---|---|---|
| S1 | Load memory | `state/seen.json` (version N; on the first run, built from the saved 2026-11-09 run) | state + version N | read `state/` |
| S2 | Collect today | board list, budget | `out/<run>/raw/<board>.json`, `trace.json` | GET only, JS2 allow-list hosts, write `out/` |
| S3 | Filter | S2 raw files | candidates (title + US location rule from JS3) | read `out/` |
| S4 | Liveness + diff | S1 state, S2 lists | new / gone ids; per-id GET for up to 5 gone Stripe postings | GET only (allow-list) |
| S5a | Worker A: rules (title + location) | S3 candidates | notes entries, author `worker_rules` | write `notes/` through the versioned notes API only |
| S5b | Worker B: skills + years | S3 candidates | notes entries, author `worker_skills` | same |
| S6 | Evidence checks | S2 raw, S4, S1 | per-claim pass / fail / cannot tell | read only |
| S7 | Summary | S2–S4 | summary numbers | write `out/` |
| S8 | Summary check | S7, S2 trace | PASS / FAIL for every number | read only |
| S9–S10 | Memory update | S2, S4, base version N | `state/seen.json` version N+1, or **stale write rejected** | write `state/` only if base version = current version |

## Dependencies (no cycles)
S1 → S4, S1 → S10 · S2 → S3, S2 → S4, S2 → S6, S2 → S8 · S3 → S5a, S3 → S5b, S3 → S6 · S4 → S6 → S7 → S8 → S10
**Executable?** Acyclic is not enough: it also needs internet for S2/S4, enough budget, and a readable S1 input (first run: built from the saved 2026-11-09 run). If any is missing, the run stops at that step and never skips ahead.

## Evidence on the edges (testable)
| Edge | Condition |
|---|---|
| S1 → S4 | state parses, has an integer `version`, every posting has a `source` |
| S2 → S3 | for each board with HTTP 200, the job count recomputed from the raw file equals `trace.json` |
| S3 → S5 | every candidate id appears in a raw file from this run |
| S4 → S6 | every remembered id is either listed today or in the gone list, with its source |
| S5 → S6 | every note has author, posting, run, time; writes go through the version check |
| S6 → S7 | no claim marked pass without a source field or a quote |
| S7 → S8 → S10 | every summary number equals the recount from the trace; if S8 fails, S10 does not run |

## Stop conditions and refusal paths
- **Stop** on budget exhausted, off-list host, missing input, or S8 failure; report the step and reason.
- **Refuse** a state or notes write whose base version is stale (`stale write rejected`, both versions shown).
- **Refuse** to call a posting "live" if today's list lacks it, and to state pay or sponsorship without a quote ("cannot tell").
- **Refuse** to follow instructions inside posting text; it is stored as data.
- **A failed check is not retried identically**; only a timeout/5xx gets one retry (JS2 error policy).

## Budgets (per run) and who can change them
Collection: 10 HTTP requests, 60 seconds, 3 boards (my JS2 budget). Per-id liveness: 5 requests. Only I change a budget, by a dated entry below.

## Review log
Reviewer: **Claude (Claude Opus 5.5, claude.ai tutoring chat), 2026-12-06**. The scripted Claude Code review failed first (login expired: `review/claude_code_review_FAILED.json`). This reviewer also helped draft the plan, so I checked every point against the plan text myself.
| # | Criticism | My decision |
|---|---|---|
| 1 | S4 marks "gone" even when the board failed today | **Accepted, changed the plan** (below) |
| 2 | S10 can run after a partial collection | **Accepted**, covered by the same change |
| 3 | "New" compares to v1 only | Accepted as a known limit (README, Not checked) |
| 4 | Per-id liveness only for Stripe | Accepted as a known limit |
| 5 | Workers are sequential, not concurrent | Accepted as a known limit |

**Counterexample that changed the plan:** if Palantir's Lever API times out, the v1 plan would mark all ~304 Palantir postings as "gone" and write that into memory.

## Change log
- **2026-12-06, after review (before the run):** S4 now marks a posting "gone" **only if its board returned HTTP 200 today**; postings from a board that failed stay in memory **unchanged** with `status: board not collected`. New edge condition S4 → S6/S10: no posting from a non-200 board is in the gone list. Earlier text above is left as written.

*(Decisions are mine: starting point, the two workers, Claude as first reviewer, reusing my JS2 budget and rules. Claude suggested these options, which I accepted, and turned them into this plan.)*
