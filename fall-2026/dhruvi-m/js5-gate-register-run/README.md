# Job Search Agent 5 — Gate, Register and Run

Author: Dhruvi Mehta
Course: INFO 7375
Persona: Priya Nair (fictional)

## Overview

JS5 extends my previous job-search agents with an approval
contract, governance register, fingerprint-based approval gate,
controlled failure experiment and claim-to-evidence graph.

## Final Release Decision: NARROW

Permitted:
- Read-only public job collection.
- Preliminary screening and human review.
- Synthetic approval experiments.

Prohibited:
- Live shortlist approval.
- Automated applications, emails or messages.
- Unauthorized access and private data collection.

## Toolchain

- Python 3.12.7, standard library.
- macOS Terminal and Git.
- jq and shasum for independent fingerprint checks.
- ChatGPT for implementation and documentation assistance.
- Separate Claude conversation for technical audit.

## Reproduction Commands

Run from the JS5 project directory.

Offline evaluation:
    python3 agent/evaluate.py

Regression tests:
    python3 -m unittest discover -s tests -v

Controlled failure:
    python3 agent/controlled_failure.py

Recovery:
    python3 agent/recover.py

Independent fingerprint verification:
    jq -cSj . evidence/original_proposal.json | shasum -a 256
    jq -cSj . evidence/changed_proposal.json | shasum -a 256

Live collection (requires internet):
    python3 agent/live.py

The controlled failure and recovery require explicit human
input. Historical approvals expire and must not be reused.
Reproduction commands may overwrite local evidence; preserve
the submitted evidence before rerunning.

## Recorded Results

- 12 of 12 synthetic evaluation cases passed.
- Synthetic skip rate: 83.33% (10 of 12).
- 12 regression tests passed after the audit change.
- 1072 public postings collected.
- 1019 postings rejected by preliminary title screening.
- 53 title matches deferred.
- Five candidates presented for human review.
- Zero live approvals.
- Changed synthetic proposal refused with old approval.
- Fresh human approval successfully recovered the experiment.
- Live-mode approval disabled after independent audit.

These results do not establish real-world eligibility accuracy.

## Documentation

- [Approval contract](APPROVAL.md)
- [Governance register](REGISTER.md)
- [Plan](PLAN.md)
- [Premortem](PREMORTEM.md)
- [Evidence graph](EVIDENCE_GRAPH.md)
- [Gap Account](GAP_ACCOUNT.md)
- [Ten-document packet](packet/README.md)
- [Independent audit](review/claude_audit.md)
- [Release decision](review/release_decision.md)
- [Friction log](FRICTIONAL.md)
- [Sources](SOURCES.md)

## Authorship

ChatGPT assisted with code and documentation.
Claude reviewed the implementation in a separate conversation.
Dhruvi executed the experiments, supplied human approval,
reviewed candidate decisions and selected the narrow release.

Neither AI review nor synthetic testing constitutes independent
human certification.

## Sign-off

### Checked and cleared

| Check | Method | Cleared by |
|---|---|---|
| Synthetic evaluation | 12 predefined cases | Dhruvi |
| Regression tests | Python unittest, 12 passed | Dhruvi |
| Changed proposal rejection | Controlled failure experiment | Dhruvi |
| Fingerprint integrity | Independent jq and SHA-256 checks | Dhruvi |
| Recovery | Fresh human approval | Dhruvi |
| Live approval restriction | Post-audit release test | Dhruvi |
| Documentation links | Automated path validation | Dhruvi |

### Not checked

1. Secure authentication of reviewer identity.
2. Real-world work authorization and sponsorship eligibility.
3. Classification accuracy across all live postings.
4. Continued availability of individual postings.
5. Complete enforcement of governance stop conditions.
6. Source redistribution permissions.

### Not claiming

- Production readiness.
- Guaranteed job suitability or eligibility.
- Independent human certification.
- Authorization to apply for jobs automatically.

### Final decision

NARROW: Approved for read-only collection,
preliminary screening and synthetic approval experiments.

Live shortlist approval remains withheld.

Signed: Dhruvi Mehta
Date: December 11, 2026
