# 03 · Action-surface map
Dhruvi Mehta · written 2026-12-19

*How this was written: Claude asked me small yes/no questions; the answers and decisions are mine. The "Where it is enforced" column lists facts about the code, added by Claude. The "never" list is copied from my own brief (docs/01-brief.md).*

| Action | What my agent is allowed to do | Who decided | Where it is enforced (added by Claude) |
|---|---|---|---|
| **Read** | Only looks at the 3 job websites (Stripe, Palantir, Linear), plus its own files | me | `agent/policy.py`: only HTTPS GET to the 3 hosts on the allow-list; everything else refused (`test_P1_only_https_GET_to_allow_list`); request budget enforced (`test_P2_budget_is_enforced`) |
| **Write** | Only inside my project folder (`out/`, `state/`, `evidence/`) | me | `agent/radar.py`, `agent/memory.py` write only under the project folder; memory rejects stale writes (`test_M1_stale_write_rejected`) |
| **Send** | Nothing: no emails, messages, or job applications | me | there is no code that sends anything; the only network calls go through `policy.get()` (GET only) |
| **Approve** | A person types their name and the fingerprint before a batch counts as approved | me | `agent/gate.py` `approve()`: refuses the agent's own name and a wrong fingerprint (`test_G5_agent_cannot_approve`, `test_G6_changed_list_voids_yes`) |

## What it must never do (from my brief)
The agent should never apply to a job on its own, never email or message a recruiter, and never give legal or immigration advice. It can tell the student which jobs to skip, but only when it can show the evidence; if it can't show the evidence, it shouldn't tell the student whether to skip the job.
