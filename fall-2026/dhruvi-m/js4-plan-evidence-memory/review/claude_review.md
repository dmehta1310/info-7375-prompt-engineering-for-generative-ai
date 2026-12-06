# Review of PLAN.md v1 (2026-12-06)
Reviewer: Claude (Claude Opus 5.5, claude.ai tutoring chat), which also helped draft the plan, so I verified each point myself.

1. S4 marks a posting "gone" whenever it is missing from today's list, even if that board failed today; nothing requires HTTP 200.
2. S10 can still run after a partial collection: S8 only checks summary numbers against the trace.
3. "New" compares against memory v1 only; on later runs it should compare against the current version N.
4. Per-id liveness exists only for Stripe; for Lever and Ashby "gone" only means "not in the list".
5. The two workers write one after another in one process, so the stale-write rule is tested only by a deliberate trigger.
Counterexample: if Palantir's Lever API times out today, following the plan exactly would mark all ~304 Palantir postings as "gone" and write that into memory v2.
