import json
from pathlib import Path
from gate import gate, fingerprint, now

p = Path("evidence")

proposal = json.loads(
    (p / "changed_proposal.json").read_text()
)

old_approval = json.loads(
    (p / "original_approval.json").read_text()
)

assert proposal["mode"] == "synthetic"

print(json.dumps(proposal, indent=2))

digest = fingerprint(proposal)

old_result = gate(proposal, old_approval)
print("Old approval:", old_result)

print("\nFingerprint:", digest)
print("Review the changed synthetic proposal.")

response = input("Type APPROVE or REJECT: ").strip()

approval = None

if response == "APPROVE":
    confirmation = input("Paste fingerprint: ").strip()

    if confirmation == digest:
        approval = {
            "reviewer": "Dhruvi Mehta",
            "fingerprint": digest,
            "decision": "APPROVE",
            "approved_at": now().isoformat(),
            "revoked": False
        }

result = gate(proposal, approval)

print("Recovery decision:", result)

report = {
    "mode": "synthetic",
    "proposal": proposal,
    "old_approval_result": old_result,
    "fresh_approval": approval,
    "recovery": result
}

(p / "recovery_final.json").write_text(
    json.dumps(report, indent=2)
)

assert old_result[0] == "REFUSE"
assert result[0] == "APPROVE"

print("PASS: Controlled failure recovery")
