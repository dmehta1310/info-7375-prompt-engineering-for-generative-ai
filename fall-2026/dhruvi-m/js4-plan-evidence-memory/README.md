# Job-Search Agent 4: The Plan, the Evidence, and the Memory
The agent now **plans before it runs** (PLAN.md, reviewed), **checks what it claims** against the source (EVIDENCE_MATRIX.md), keeps a **versioned memory** that rejects stale writes and knows when "remembered" is not "live" (MEMORY.md), and runs **two workers on one notes file** with a premortem (PREMORTEM.md). Persona: **Priya Nair** (fictional).

**Started from:** my JS3 agent (`../js3-filter-tool-score/`) and my JS2 collector rules and saved 2026-11-09 run (`../js2-loop-tools-diff/`).

## Language, toolchain, setup
Python 3.12.7, standard library only; **setup: none**. git; Claude (Claude Opus 5.5 in my claude.ai tutoring chat) reviewed the plan; the scripted Claude Code review failed (expired login); macOS Terminal. The run needs internet (public board APIs on the allow-list) and reads `../js2-loop-tools-diff/out/runs/2026-11-09T220326Z_LIVE` from the same repo.

## Exact commands (from a fresh clone)
- `cd info-7375-prompt-engineering-for-generative-ai/fall-2026/dhruvi-m/js4-plan-evidence-memory`
- `python3 -m unittest discover -s tests -v` runs the tests (no network)
- `python3 agent/js4.py review` has Claude review PLAN.md (needs Claude Code)
- `python3 agent/js4.py run` performs the planned run (live; writes `out/<run>/`, `state/`, `notes/`)
- `python3 agent/make_docs.py` writes the reports from the latest run

## What ran
| Step | Result | Where |
|---|---|---|
| PLAN.md v1, before any run | committed `1499e18` | PLAN.md |
| Claude review (model Claude (claude.ai chat), 2026-12-06) | my decisions in PLAN.md "Review log" (`1499e18`) | `review/` |
| Live run `2026-12-06T210439Z_LIVE` | 1082 postings; edge recount matches trace: True | `out/2026-12-06T210439Z_LIVE/` |
| Evidence checks + planted error | real summary PASS, planted FAIL | EVIDENCE_MATRIX.md |
| Memory | v1 → v2; stale write rejected; 217 new / 242 gone; 5 gone postings checked per id | MEMORY.md |
| Two workers + premortem + injection | stale write rejected: based on version 64, current is 65; wo…; injection stored as data | PREMORTEM.md |

## Sign-off — Job-Search Agent 4
**Checked**
- Stale writes are rejected and history is kept → `test_S1_versions_increase_and_history_is_kept`, `test_S2_stale_write_rejected`, and the real run (MEMORY.md). *How: with Claude's help* (Claude wrote code and tests; I ran them).
- Two workers can't silently overwrite each other's notes → `test_N1_two_workers_same_base_second_rejected` + the triggered premortem.
- Posting text is data → `test_N2_injection_text_is_data` + the seeded injection in the run.
- A planted summary number is caught → `test_C1_planted_number_caught` + the run. *How: by recomputation* (the check recounts from the trace).
- Pay/sponsorship need a quote; the policy refuses off-list hosts and POST → `test_C2_…`, `test_C3_…`.
- "Fresh is not true" → *by a fresh lookup*: per-id GETs against the board API for postings memory listed as live.

**Not checked**
1. **Liveness for Lever and Ashby per id**: I checked gone postings per id only for Stripe (budget of 5); for the others "gone" means "not in today's list".
2. **Sponsorship and pay meaning**: the checks only find a quote; they don't confirm what the quote means (e.g. "we do not sponsor" also counts as "states something").
3. **Real concurrency**: the two workers ran one after another in one process; the stale-write rule was triggered on purpose, not by truly simultaneous writers.
4. **Claude's review completeness**: I checked each criticism it raised; I did not check for problems it missed.
5. **"New" across many runs**: "new" compares against memory v1 (correct for this first JS4 run; later runs should compare against the current version).
6. **An independent reviewer**: my plan reviewer (Claude in my tutoring chat) also helped draft the plan; no classmate or TA reviewed it.
7. **The review fix in action**: all 3 boards returned HTTP 200 in my run, so the new "failed board cannot mark postings gone" path never ran; it is in the code but not exercised by a real failure or a test.

**Not claiming**
- That the two workers are independent opinions (they are not; see PREMORTEM.md).
- That any posting is still live after this run, or that the checks prove a posting is a good fit for Priya.

**Signed:** Dhruvi Mehta, 2026-12-06

## Driver's seat
| Part | What Claude should do | What I should do | Why it stays mine |
|---|---|---|---|
| The plan | Draft PLAN.md from my choices; review it by script | Accept or reject each criticism; decide what changes | I own what the run is allowed to do |
| The checks | Write checks and run them | **Decide which check counts as independent** of the claim it checks | A check that reads the same thing as the generator is not evidence; only I can sign off that a check fails differently |
| The memory | Write the versioned store | Approve what goes into memory | Memory decides what I'm told is "new" next time |
| The workers | Write both workers | Judge honestly whether they are independent | Two copies of my own rules are not two opinions |

**Fresh-clone test:** `evidence/fresh_clone_test.txt` (tests run from a new clone of GitHub).
