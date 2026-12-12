# JS5 - Live Run Plan

## Objective

Evaluate public job postings for the fictional persona
Priya Nair while enforcing governance and human approval.

## Owner's Reasoning

The agent may overlook important and relevant information
in job descriptions, resulting in incorrect recommendations
or missed opportunities.

Human verification is necessary because discrepancies
can occur between the agent's interpretation and the
actual job requirements.

## Execution Plan

1. Read the approval contract and governance register.
2. Collect public postings from the three approved boards.
3. Evaluate relevance, location and eligibility.
4. Refuse unsuitable postings.
5. Defer postings with missing authorization evidence.
6. Independently verify shortlisted postings.
7. Present no more than five jobs for human review.
8. Require explicit fingerprint-bound approval.
9. Record decisions and supporting evidence.
10. Audit claims and determine the final release decision.

## Resource Budget

- Maximum 10 API requests.
- Maximum 60 seconds for collection.
- Maximum five jobs per human review.
- Target evaluation skip rate: at least 50%.

## Independent Verification

Use separate fresh API requests to verify posting IDs
and content against the original collection.

The owner must manually inspect relevant requirements
and eligibility evidence before approving a shortlist.

A failed API request does not prove that a job is dead.

## Stop Conditions

- Unauthorized source or action.
- Missing or invalid approval.
- Changed posting content.
- Privacy or governance violation.
- Exhausted resource budget.

## Authorship

Owner's reasoning supplied by Dhruvi Mehta.
Wording, structure and technical planning assisted
by ChatGPT.

No live execution results are claimed in this plan.
