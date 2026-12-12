# Human Release Decision

Owner: Dhruvi Mehta
Date: December 11, 2026

Decision: NARROW

## Original Owner Reasoning

"because other opts might affect the working of agent"

## Refined Reasoning

I chose to narrow the agent's scope because stopping
it entirely would eliminate its useful functionality,
while releasing it without restrictions could lead
to unreliable decisions.

The agent can continue collecting public job postings
and presenting them for human review, but live
shortlist approvals must remain disabled.

## Audit Prediction Outcome

My prediction about keyword filtering and eligibility
checks was confirmed by the independent audit.

The audit also identified additional weaknesses in
approval authentication, revocation, evidence
verification and live gate integration.

## Release Boundary

Permitted:
- Read-only public job collection.
- Preliminary screening.
- Human review of supporting evidence.
- Synthetic approval gate experiments.

Not permitted:
- Live shortlist approval.
- Automated job applications.
- External communications.
- Claims of verified candidate eligibility.

## Authorship

Release decision and original reasoning supplied
by Dhruvi Mehta. Wording refined by ChatGPT.
