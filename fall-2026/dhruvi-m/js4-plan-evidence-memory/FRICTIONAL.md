# FRICTIONAL: my honest log (JS4)
*How this file was written: the events and decisions are mine; Claude (my tutoring chat) wrote the sentences from events I confirmed. Each entry points to a commit or file.*

**My reflection (my own words):** "I was genuinely surprised that 242 jobs disappeared between Nov 9 and today."

## 2026-12-06: The scripted plan review failed
- **What happened:** my plan was committed first, then `python3 agent/js4.py review` ran Claude Code to review it, but its login had expired ("this login reached its time limit"). The failed attempt is saved in `review/claude_code_review_FAILED.json`.
- **What I did:** with little time left, the Claude in my tutoring chat reviewed the plan instead. It had also helped draft the plan, so it is not an independent reviewer; I checked each point against the plan text before deciding (PLAN.md, Review log).

## 2026-12-06: The review's counterexample changed my plan
- **What happened:** the review showed that if one board failed (e.g. Lever timing out), my plan would mark all ~304 Palantir postings as "gone" and save that into memory.
- **Accepted / changed:** I accepted it. S4 now marks "gone" only for boards that returned HTTP 200, and postings from a failed board stay unchanged (PLAN.md, Change log; `agent/js4.py`). I accepted the other 3 points as known limits instead of changing the plan.

## 2026-12-06: Premortem before the failure
- **What happened:** I committed PREMORTEM.md (lost update on the shared notes; instructions inside a posting) **before** the run, then triggered both on purpose. Results are in PREMORTEM.md.
- **Unresolved:** the two workers ran one after another, so I have not tested truly simultaneous writes.

## 2026-12-06: Very little time
- **What happened:** I worked on JS4 with about an hour before my deadline, so Claude built the code and documents in one go and I ran them, made the review decisions, and checked the outputs. Some checks (Lever/Ashby per-id liveness, meaning of sponsorship quotes) are limits I logged, not things I verified.
