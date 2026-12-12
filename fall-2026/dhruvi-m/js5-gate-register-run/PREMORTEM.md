# JS5 - Premortem

## Owner's Primary Concern

The agent may miss important information and produce
recommendations that do not reflect actual requirements.

## Predicted Failures

### F1 - Stale posting

A previously available job may no longer exist.

Control: Independent fresh source verification.

### F2 - Keyword false friend

A job may contain Analyst in its title but have
responsibilities unrelated to the persona.

Control: Inspect actual responsibilities and skills.

### F3 - Authorization discrepancy

The agent may mistake missing sponsorship information
for confirmed eligibility.

Control: Defer when authorization is unclear.

### F4 - Changed posting after approval

The original approval may no longer match the posting.

Control: Recheck content and invalidate old approval.

### F5 - Excessive human review burden

Too many recommendations may encourage careless approval.

Control: Maximum five jobs per review.

### F6 - Source failure

A failed API request may be interpreted as a dead posting.

Control: Record source failure and defer judgment.

## Recovery Policy

Do not bypass failed controls.
Correct the discrepancy, collect fresh evidence and
request new human approval where required.

## Authorship

Primary concern supplied by Dhruvi Mehta.
Technical failure scenarios and controls were developed
with ChatGPT assistance.

These are predictions, not observed live results.
