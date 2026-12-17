# 05 · Gates: the human approval gate (contract, written before any code)
Dhruvi Mehta · written 2026-12-17

*How this was written: Claude asked me one question at a time with context from my earlier work; the answers and decisions are mine, and Claude only fixed grammar and layout. My test (`tests/test_my_gate.py`) was written before any gate code existed: I chose the test case and the expected answer; Claude gave me the empty test layout.*

## 1. What is being approved
Before approving, the student should see each job's **title and company** (otherwise two jobs can look identical, e.g. two Stripe jobs in San Francisco), plus its **location, liveness, sponsorship, and CPT timeline**. The one that matters most to me is sponsorship, because an international student on an F-1 visa needs sponsorship in the future, so it helps the student make the right decision. Liveness should also be shown before approving, because there might be discrepancies.

If the list changes after approval, because a job closed or changed, the "yes" won't count for the changed list.

## 2. Who can approve, and when it expires
The agent cannot approve its own list, because there might be discrepancies and it cannot be trusted that much. A "yes" should last 3 days, because it takes time to understand whether the job is still available. If something changes within that time, the "yes" changes too.

## 3. No / not yet / someone else
- **NO:** when the job is outside the US.
- **NOT YET:** when it can't decide right now: a board failed today, the check didn't run, or a job came back 404 (it might be a temporary issue on the company's side, so it's better to wait).
- **SOMEONE ELSE:** when two companies have similar names; the student should check with a real advisor.

*(Change made while writing: I first said a 404 means NO, then decided it means NOT YET, because a 404 might be temporary.)*

## 4. How many jobs one review covers
I can only look at about 10 jobs carefully in one go. The rest wait for the next review, in batches of 10.

## 5. My test (written before the code)
If "Data Analyst, SF" at Stripe in San Francisco comes back 404, the gate must say NOT_YET. (`tests/test_my_gate.py`)
