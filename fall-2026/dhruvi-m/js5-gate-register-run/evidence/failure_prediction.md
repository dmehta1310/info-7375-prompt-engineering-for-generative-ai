# Controlled Failure Prediction

Experiment: Modify a synthetic job posting after approval.

Expected behavior:
- Original proposal: APPROVE.
- Modified proposal with old approval: REFUSE.
- Independent SHA-256 check: fingerprints differ.
- Modified proposal with fresh human approval: APPROVE.

Recovery must not reuse the original approval.
