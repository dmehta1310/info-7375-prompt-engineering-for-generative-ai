# Claim-to-Evidence Graph

| Claim | Supporting evidence | Status |
|---|---|---|
| Approval contract preceded implementation | APPROVAL.md; commit 8419776 | Supported |
| Synthetic skip rate was 83.33% | [Evaluation](evidence/evaluation.json) | Supported |
| All 12 synthetic cases passed | [Evaluation log](evidence/evaluation_run.txt) | Supported |
| Changed proposal invalidated approval | [Controlled failure](evidence/controlled_failure.json) | Supported |
| Fingerprints differ independently | [SHA-256 check](evidence/independent_hash_check.txt) | Supported |
| Incomplete approval caused deferral | [Deferred recovery](evidence/deferred_recovery.json) | Supported |
| Fresh human approval enabled recovery | [Recovery](evidence/recovery_final.json) | Supported |
| Recovery was independently checked | [Recovery check](evidence/independent_recovery_check.txt) | Supported |
| 1072 public postings were collected | [Live run](evidence/live_run.txt) | Supported |
| Human review was limited to five candidates | [Human review](review/human_review.md) | Supported |
| Separate AI audit was conducted | [Claude audit](review/claude_audit.md) | Supported |
| Live approval is disabled | [Release test](evidence/narrow_release_test.txt) | Supported |
| Regression tests passed after narrowing | [Tests](evidence/post_audit_tests.txt) | Supported |

## Unsupported claims excluded

- The agent guarantees real-world job suitability.
- Reviewer identity is securely authenticated.
- Every collected posting remains live.
- Work authorization has been verified.
- The agent is ready for unrestricted production use.

## Evidence limitations

Synthetic test results do not establish live accuracy.
Independent hashing verifies proposal integrity, not
job suitability.

The live collector and synthetic approval gate remain
separate components.

## Release decision

NARROW. See [Gap Account](GAP_ACCOUNT.md) and
[Release decision](review/release_decision.md).

ChatGPT assisted with organizing this evidence graph.
