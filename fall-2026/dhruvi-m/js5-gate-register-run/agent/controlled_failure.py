import json
from copy import deepcopy
from pathlib import Path
from gate import gate, make_proposal, fingerprint, serialize, now
from evaluate import sample

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "evidence"

original = make_proposal([sample(1)])

def human_review(proposal):
    print(json.dumps(proposal, indent=2))
    digest = fingerprint(proposal)
    print("Fingerprint:", digest)

    response = input(
        "Type APPROVE followed by the fingerprint to approve: "
    )

    if response != "APPROVE " + digest:
        return None

    return {
        "reviewer": "Dhruvi Mehta",
        "fingerprint": digest,
        "decision": "APPROVE",
        "approved_at": now().isoformat(),
        "revoked": False
    }

print("PHASE 1: Original synthetic proposal")
approval = human_review(original)

if approval is None:
    raise SystemExit("DEFER: No human approval")

before = gate(original, approval)
print("Original decision:", before)

changed = deepcopy(original)
changed["jobs"][0]["title"] = "Data Analyst II"

(OUT / "original_proposal.json").write_bytes(
    serialize(original)
)
(OUT / "changed_proposal.json").write_bytes(
    serialize(changed)
)

print("\nPHASE 2: Controlled failure")
failure = gate(changed, approval)
print("Changed decision:", failure)

assert before[0] == "APPROVE"
assert failure[0] == "REFUSE"

(OUT / "original_approval.json").write_text(
    json.dumps(approval, indent=2)
)

print("\nOld fingerprint:", fingerprint(original))
print("New fingerprint:", fingerprint(changed))

print("\nPHASE 3: Fresh human review")
new_approval = human_review(changed)
recovery = gate(changed, new_approval)
print("Recovery decision:", recovery)

report = {
    "mode": "synthetic",
    "original": before,
    "controlled_failure": failure,
    "recovery": recovery,
    "original_fingerprint": fingerprint(original),
    "changed_fingerprint": fingerprint(changed),
    "fresh_approval": new_approval
}

(OUT / "controlled_failure.json").write_text(
    json.dumps(report, indent=2)
)

print("\nEvidence saved.")
