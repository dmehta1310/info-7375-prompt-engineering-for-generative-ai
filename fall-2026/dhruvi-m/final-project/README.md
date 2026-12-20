# Ghost-Job Trust Radar (INFO7375 final project)
Dhruvi Mehta · fall 2026 · persona: **Priya Nair** (fictional international student on F-1 CPT; `config/persona.json`)

An agent that watches three public job boards and, for each relevant posting, checks **whether it is still live**, **whether a hire could finish before Priya's CPT end date**, and **whether the company has a sponsorship record** in a course dataset. Every value shows its source. A **person** must approve each batch of at most 10 jobs, bound to a SHA-256 fingerprint of exactly what they saw. It never applies, emails, or messages anyone.

**What changed since my October pitch:** see [docs/01-brief.md](docs/01-brief.md) ("What changed since my October pitch"). In short: one script on made-up postings became an agent watching 3 real boards, with memory, real liveness checks, and a human gate. I dropped the SOC-code fit signal.

## Where each agentic part lives
| Part | Where |
|---|---|
| Loop (observe → decide → act → record → stop) | `agent/radar.py` `run()` |
| Budget (60 requests, 120 seconds) | `config/budget.json`, enforced in `agent/policy.py` and `agent/radar.py` |
| Tools + permission policy in code (HTTPS GET to 3 allow-listed hosts only) | `agent/policy.py` |
| Memory / state (versioned; stale writes rejected) | `agent/memory.py`, `state/` |
| Stop condition (budget, CPT gate fail, all candidates checked; never "the model said done") | `agent/radar.py`; [docs/04-plan.md](docs/04-plan.md) |
| Human gate (approve / NO / NOT_YET / SOMEONE_ELSE, fingerprint, 3-day expiry, batches of 10) | `agent/gate.py`; contract in [docs/05-gates.md](docs/05-gates.md) |

## Language, toolchain, setup
Python 3 (standard library only; tested with Python 3.12 on macOS). git. No installs needed. The live run needs internet access to the three public board APIs.

## Exact commands (from a fresh clone)
```
git clone https://github.com/dmehta1310/info-7375-prompt-engineering-for-generative-ai.git
cd info-7375-prompt-engineering-for-generative-ai/fall-2026/dhruvi-m/final-project
PYTHONPATH=agent python3 -m unittest discover -s tests -v     # 18 tests, no internet needed
python3 agent/radar.py run                                     # live run (internet)
python3 agent/radar.py review                                  # shows up to 10 READY jobs + the fingerprint
python3 agent/radar.py approve --approver "<your name>" --fingerprint <fingerprint>
python3 agent/radar.py check                                   # does the saved approval still count?
python3 agent/evaluate.py                                      # held-out, name variants, liveness, 11 failure cases
python3 agent/controlled_failure.py trigger                    # the controlled failure from my premortem
python3 agent/check_links.py                                   # every link in the packet points to a real file
```

## What ran, and what did not
**Ran (2026-12-19):** 18 tests pass, including mine (`evidence/tests_after_code.txt`); live run `out/2026-12-19T203822Z_LIVE` (3 boards answered; 128 new and 364 gone since my Dec 6 memory; 15 READY, 14 SOMEONE_ELSE; 32/60 requests); controlled failure triggered and recovered (`evidence/controlled_failure.json`); evaluation (`evidence/eval.json`): held-out relevance **31/35 (misses my 9/10 pass mark)**, name variants 4/4, liveness vs my browser checks 10/10, deliberate failure cases 11/11.
**Human gate on real jobs:** I approved batch 1 of run `2026-12-19T223145Z_LIVE` (fingerprint `34337b17…64dd1`, expires 2026-12-22) and `check` confirmed it counts (`state/approval.json`). **Bug found and fixed:** the second run re-counted 364 already-gone jobs; after the fix the next run reported 0 gone (commit `298aed1`; see FRICTIONAL.md). **Stranger run:** my friend P ran it from this README; see [STRANGER-RUN.md](STRANGER-RUN.md).
**Did not run / not done:** no closed live job was tested; the dataset date range is not shown; Linear has no per-job liveness check.

## The packet (ten documents)
1. [Brief](docs/01-brief.md) · 2. [Data boundary](docs/02-data-boundary.md) · 3. [Action-surface map](docs/03-action-surface.md) · 4. [Plan](docs/04-plan.md) · 5. [Gates](docs/05-gates.md) · 6. [Premortem](docs/06-premortem.md) · 7. [Evidence](docs/07-evidence.md) · 8. [Artifact](docs/08-artifact.md) · 9. [Audit note](docs/09-audit-note.md) · 10. [Transfer reflection](docs/10-transfer-reflection.md)
Also: [STRANGER-RUN.md](STRANGER-RUN.md) · [SOURCES.md](SOURCES.md) · [FRICTIONAL.md](FRICTIONAL.md)

## Sign-off
**Checked**
- My gate rule "a 404 means NOT_YET": `tests/test_my_gate.py::test_404_means_not_yet`. *How: by a test I wrote before reading Claude's code* (it failed first, `evidence/my_test_before_code.txt`, then passed).
- My name rule: `test_S1`–`test_S4` and, independently, my hand-made name list (4/4, `data/hand_name_list.csv`). *How: by hand* (I looked at the CSV rows myself) *and with Claude's help* (Claude wrote the tests).
- The controlled failure: old rule triggered, caught by my hand-made list (3 disagreements), recovered with my rule (4/4), reviewed by me (`evidence/controlled_failure.json`). *How: by hand + by recomputation.*
- Liveness: 10/10 agreement with the 10 job pages I opened in my browser (`data/liveness_by_hand.csv`). *How: by hand.*
- Gate, policy, memory: `test_G1`–`test_G9`, `test_P1`, `test_P2`, `test_M1`. *How: with Claude's help* (Claude wrote these tests; I ran them).

**Cleared by:** the approval gate can only be cleared by a person typing their name and the fingerprint (I am the only approver); the controlled-failure recovery was reviewed and accepted by me.

**Not checked**
1. Whether the agent catches a closed job on live data (all 10 browser checks were open).
2. Whether a real international student would agree with the shortlist (Priya is made up).
3. Claude's code line by line (I ran the tests but didn't read every line).

**Not claiming:** I'm not claiming "no record" means a company never sponsors.

**Signed:** Dhruvi Mehta, 2026-12-19

## Driver's seat
| Part | What Claude did | What I did | Why that part stays mine |
|---|---|---|---|
| Brief, gate contract, premortem, decisions | asked questions, gave context, fixed grammar | answered every question and made every decision | the project's purpose and limits are my responsibility |
| My test | gave the empty test layout | chose the case and the expected answer, before any gate code existed | the gate must follow my rule, not Claude's |
| Code and Claude's tests | wrote all code in `agent/` and `tests/test_agent.py` | ran everything on my machine, reviewed results | I'm responsible for what it does when I run it |
| Name list and liveness checks | built the tools to compare | looked at the CSV myself; opened 10 job pages myself | an independent check must come from outside the code |
| Job titles | the filter flags titles by keyword | I'll keep deciding whether a job title really fits (my reflection) | keyword matches let false friends through ("Analyst Relations Senior Manager") |

## Demo
- **Link:** https://drive.google.com/file/d/1OhBEV_qLGK2yyPS8RNEpLKhu_tfWvd36/view?usp=sharing
- **Filename:** `WhatsApp Video 2026-12-20 at 01.18.49.mp4` (4 min 57 s; narrated by me; recorded with Zoom on 2026-12-20; this copy was transferred via WhatsApp)
- **SHA-256:** `b654fd8490d86f8c50b92d8560d4c2dbd18cf3af2b98015eabc134911fa54b8e`
- The MP4 is kept out of GitHub; it is included in the Canvas zip.

## Contact
To contest a result or report a problem: **mehta.dh@northeastern.edu** (every result shows its source row, so you can point to exactly what is wrong).

## Fresh-clone test
See `evidence/fresh_clone_test.txt`.
