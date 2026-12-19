# SOURCES
## What I used
- **Public job-board APIs** (read only, HTTPS GET): Greenhouse (Stripe), Lever (Palantir), Ashby (Linear).
- **80 Days to Stay CSV** from the course's Reallocation Engine repository (`the-reallocation-engine/data/80-days-to-stay/`). Only company name and approval numbers are copied into `data/sponsor_subset.csv`; provenance in `data/sponsor_subset_provenance.json`.
- **My earlier work:** `agent/timeline_gate.py` (my Reallocation Engine code, copied unchanged), `agent/js3_filter.py` + `config/filter_v2.json` (my JS3 filter), `data/labels/` (my JS3 hand labels), and my JS4 memory (`state/history/v1.json` seed).
- Python 3 standard library only. No third-party packages.

## What I wrote
The brief, gate contract, my test's case and expected answer, the premortem, data-boundary labels, action-surface answers, plan reasoning, audit prediction and judgments, decision and reflection, sign-off choices, and FRICTIONAL entries: all my answers to Claude's questions (grammar fixed only; picks from Claude's lists are marked in each file). My hand-made name list and my 10 browser checks.

## What Claude contributed
- **Claude (claude.ai tutoring chat, Claude Opus 5.5), 2026-12-17 to 2026-12-19:** asked the questions and gave context for every document; wrote all code in `agent/` (except my `timeline_gate.py` and my JS3 filter, which it reused) and `tests/test_agent.py`; gave me the empty layout for my test; wrote the factual columns marked as Claude's (code enforcement, plan steps, evidence tables), README, SOURCES, and the evidence/artifact documents; reviewed the project (recorded in the audit note, with the limit that it also helped build it).
- I ran every command on my own machine, made every decision, and judged every review finding.

## Licenses
No third-party code. Job postings belong to their companies and are used read-only for coursework. The 80 Days to Stay data is course material.
