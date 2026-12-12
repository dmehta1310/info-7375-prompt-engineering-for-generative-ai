# JS5 - Governance Register

## 1. Purpose

The agent assists a fictional job seeker, Priya Nair,
by evaluating public job postings and preparing
shortlists for human review.

It is a decision-support system, not an autonomous
job application system.

## 2. Data Classification

| Data | Classification | Permitted use |
|---|---|---|
| Public job postings | Public | Read and evaluate |
| Priya Nair persona | Synthetic | Eligibility evaluation |
| Synthetic test postings | Synthetic | Controlled testing |
| Approval records | Personal | Reviewer accountability |
| Real resumes and credentials | Restricted by project policy | Prohibited |

Public availability does not automatically authorize
unrestricted collection or redistribution.

## 3. Approved Sources

- Stripe: Greenhouse public job API.
- Palantir: Lever public job API.
- Linear: Ashby public job API.

Only approved public endpoints and read-only GET
requests are permitted.

No authenticated access or unauthorized scraping.

## 4. Storage and Retention

- persona/: fictional candidate information.
- evidence/: evaluation, approval and failure records.
- out/: permitted job collection results.
- review/: audit findings and reviewer decisions.
- packet/: governance and evidence documents.

Storage is limited to the local coursework directory
and approved coursework repository.

Unnecessary raw data should be deleted within 30 days
after grading, subject to university retention rules.

Deletion must consider local copies, submitted archives
and repository history. Deletion from a working folder
does not guarantee removal from Git history.

No credentials, real resumes or third-party private
information may be committed.

## 5. Ownership and Accountability

Accountable owner: Dhruvi Mehta.
Authorized reviewer: Dhruvi Mehta.

The owner is responsible for reviewing evidence,
resolving discrepancies, approving proposals and
pausing or stopping the agent.

The agent cannot approve its own actions.

Reviewer identity is based on a local trust assumption.
Strong identity authentication is not implemented.

## 6. Action Boundaries

Permitted:
- Read approved public job sources.
- Evaluate job relevance and eligibility evidence.
- Prepare shortlists.
- Record decisions and supporting evidence.

Prohibited:
- Automatically apply for jobs.
- Send emails or messages.
- Log in to external accounts.
- Collect other people's private information.
- Scrape outside the approved allow-list.
- Bypass human approval.
- Reuse expired or invalidated approvals.

## 7. Pause and Stop Conditions

REFUSE:
Confirmed mismatch, dead posting, unauthorized action
or invalid approval fingerprint.

DEFER:
Missing evidence, unclear authorization, failed source,
expired approval or exceeded attention budget.

ESCALATE:
Conflicting eligibility information requiring
specialist human judgment.

STOP:
Privacy breach, unauthorized access attempt or
repeated failure of governance controls.

The human owner may pause or stop the agent at any time.

## 8. Human Attention Budget

A maximum of five jobs may be presented per proposal.

Additional jobs must be deferred to a separate review.
The agent must not silently approve excess postings.

## 9. Consent and Contestability

No private information about another person may be
collected without appropriate consent and authorization.

The human reviewer may challenge any recommendation,
request supporting evidence, reject a proposal or
revoke an existing approval.

A changed proposal requires fresh review.

## 10. Owner's Rationale

I believe the agent should never automatically apply
for a job because discrepancies may exist in its
interpretation of job requirements, eligibility and
posting accuracy.

Human verification is necessary before taking any
consequential action. The agent should support
decision-making rather than replace human judgment.

## 11. Authorship and Limitations

Governance decisions were confirmed by Dhruvi Mehta.

The owner's rationale originated from Dhruvi's concern
about discrepancies and unreliable agent decisions,
with wording refined by ChatGPT.

ChatGPT assisted with drafting this register.

This register defines project governance commitments.
It does not establish that every control has been
implemented, independently tested or legally certified.
