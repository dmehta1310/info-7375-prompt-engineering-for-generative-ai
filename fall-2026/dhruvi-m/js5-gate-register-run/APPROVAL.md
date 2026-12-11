# JS5 - Approval Contract

Status: Defined before gate implementation.
Persona: Priya Nair (fictional).

## 1. Proposal

The proposal contains the exact shortlisted jobs,
including their IDs, titles, companies, locations,
URLs, supporting evidence, run date and expiry.

The scope is limited to Stripe, Palantir and Linear.

## 2. Approval Predicate

Dhruvi Mehta is the authorized human reviewer.

Approval requires:
- A matching proposal fingerprint.
- Verified job liveness.
- Relevant role and US location.
- No unresolved eligibility concerns.
- No more than five jobs per review.
- A complete and unexpired proposal.
- Explicit human approval.

The agent cannot approve its own proposal.

## 3. Fingerprint

Use SHA-256 over the exact serialized proposal,
including its content, scope and expiry.

Any change to a posting invalidates the previous
approval and requires a new human review.

## 4. Expiry

A proposal expires 24 hours after creation.
Approval cannot extend beyond that expiry.
Expired or revoked approvals cannot be reused.

## 5. Refusal, Deferral and Escalation

REFUSE: Dead posting, confirmed location or
authorization mismatch, invalid fingerprint,
irrelevant role or unauthorized approval.

DEFER: Missing evidence, unclear work authorization,
failed board, expired proposal or excess review items.

ESCALATE: Conflicting eligibility requirements or
questions requiring specialist human judgment.

## 6. Evaluation Set

Include both suitable and unsuitable postings.

Negative cases will include:
- Dead posting.
- Non-US posting.
- Authorization mismatch.
- Keyword-only match such as Mobility Tax Analyst.
- Missing evidence.
- Relevant title with unsuitable responsibilities.

The target skip rate is at least 50 percent.

Skip rate = skipped postings / evaluated postings * 100.

Actual results will be recorded after execution.
The evaluation will also check whether suitable
postings were incorrectly skipped.

## 7. Attention Budget

A human reviewer can review a maximum of five
jobs per proposal. Additional jobs are deferred
to a separate review, not silently approved.

## 8. Boundaries

The agent may only read permitted public job data.
It must never apply, email, message, log in,
collect private personal data or access sources
outside the approved allow-list.

Approval authorizes shortlist use only.

## 9. Controlled Failure - Planned

After a simulated approval, deliberately change
one posting in the proposal.

Expected result: the original approval becomes invalid.

Independent check: recompute the proposal fingerprint
using a separate command-line utility and compare it
against the approved fingerprint.

Recovery requires reviewing the changed proposal
and obtaining a new approval.

This experiment has not yet been executed.

## 10. Authorship

The contract was drafted with ChatGPT assistance.
The six core design decisions were confirmed by
Dhruvi before implementation.
