# FRICTIONAL: my honest log (final project)
Dhruvi Mehta

*The three entries under "In my words" are mine (Claude asked the questions; I answered; grammar fixed only). The commit table below is a factual record from git, added by Claude for traceability.*

## In my words (2026-12-19)
**What happened:** My own test failed first, and the old name rule missed Stripe, exactly as my premortem predicted.

**What I accepted and what I didn't:**
- Accepted: Claude suggested the student also see title and company, and I agreed after the two-identical-jobs example.
- Went my own way: Ship decision. Claude said it was hard to defend, and I chose it anyway.

**The second run (in my words):** it stoppped the working and then it ran smoothly.
*(Factual record, added by Claude: my second live run, `out/2026-12-19T223145Z_LIVE`, reported "0 new, 364 gone", re-counting jobs already marked gone in the first run. The fix in `agent/radar.py` makes "gone" skip jobs already marked gone; the next run, `out/2026-12-19T223305Z_LIVE`, reported "0 new, 0 gone". Commit `298aed1`.)*

**The second run (in my words):** it stoppped the working and then it ran smoothly.
*(Factual record, added by Claude: my second live run, `out/2026-12-19T223145Z_LIVE`, reported "0 new, 364 gone", re-counting jobs already marked gone in the first run. The fix in `agent/radar.py` makes "gone" skip jobs already marked gone; the next run, `out/2026-12-19T223305Z_LIVE`, reported "0 new, 0 gone". Commit `298aed1`.)*

**Still unresolved:** the false-friend titles still reach READY.

## Decisions I changed along the way (from my own documents)
- A 404 first meant NO to me, then I changed it to NOT YET, because a 404 might be temporary (`docs/05-gates.md`).
- I first labeled the saved runs "personal," then changed it to "public" after checking that they only contain public postings (`docs/02-data-boundary.md`).
- I first chose to show officers' names, then decided not to, because the agent only needs the sponsorship numbers (`docs/01-brief.md`).

## Traceability (from git log)
| Commit | What |
|---|---|
| `b5edccd` (2026-12-17) | brief, before any code |
| `247d32e` (2026-12-17) | gate contract + my test, run before any gate code (failed, as intended) |
| `cef205b` (2026-12-17) | premortem, before any code |
| `50654db` (2026-12-19) | first live run + review |
| `26216e5` (2026-12-19) | controlled failure triggered with my hand-made list |
| `80e97e0` (2026-12-19) | recovery, reviewed and accepted by me |
| `89e6270` (2026-12-19) | evaluation |
| later commits | data boundary, action surface, plan, audit (prediction committed before review), reflection, this packet |
