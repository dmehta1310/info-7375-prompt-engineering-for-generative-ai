"""The human approval gate, implemented from MY contract (docs/05-gates.md) and MY test (tests/test_my_gate.py).

decide(jobs)  -> "NO" | "NOT_YET" | "SOMEONE_ELSE" | "READY"
  NO           a job is outside the US                                (contract 3)
  NOT_YET      a job's liveness check did not return 200: 404, a failed board, or no check at all (contract 3)
  SOMEONE_ELSE a company name is UNSURE in the sponsorship lookup     (contract 3)
fingerprint(batch) -> SHA-256 of exactly what the approver sees: title, company, location, liveness, sponsorship, CPT
approve / check: only a person (never the agent) can approve; a yes lasts 3 days; a changed list voids it (contract 1-2)
batches of 10 (contract 4)
"""
import hashlib
import json
from datetime import datetime, timedelta, timezone

SHOWN = ["board", "id", "title", "company", "location", "liveness_http", "sponsorship", "cpt"]
BATCH = 10
EXPIRY = timedelta(days=3)
AGENT_NAMES = {"agent", "radar", "claude", "system"}


def job_decision(j):
    if j.get("us") is False:
        return "NO"
    if j.get("liveness_http") != 200:
        return "NOT_YET"
    if (j.get("sponsorship") or {}).get("result") == "UNSURE":
        return "SOMEONE_ELSE"
    return "READY"


def decide(jobs):
    """The whole list's decision: the most serious one wins (NO, then NOT_YET, then SOMEONE_ELSE)."""
    ds = {job_decision(j) for j in jobs}
    for d in ("NO", "NOT_YET", "SOMEONE_ELSE"):
        if d in ds:
            return d
    return "READY"


def batches(jobs):
    return [jobs[i:i + BATCH] for i in range(0, len(jobs), BATCH)]


def view(j):
    return {k: j.get(k) for k in SHOWN}


def fingerprint(batch):
    blob = json.dumps([view(j) for j in batch], sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode()).hexdigest()


def approve(batch, approver, typed_fingerprint, now=None):
    now = now or datetime.now(timezone.utc)
    if (approver or "").strip().lower() in AGENT_NAMES or not (approver or "").strip():
        return {"accepted": False, "why": "only a person can approve; the agent cannot approve its own list"}
    if decide(batch) != "READY":
        return {"accepted": False, "why": f"gate says {decide(batch)}; nothing to approve yet"}
    if typed_fingerprint != fingerprint(batch):
        return {"accepted": False, "why": "the fingerprint you typed is not the fingerprint of this list (did it change?)"}
    return {"accepted": True, "approver": approver, "fingerprint": typed_fingerprint,
            "approved_at": now.isoformat(timespec="seconds"), "expires_at": (now + EXPIRY).isoformat(timespec="seconds"),
            "items": [view(j) for j in batch]}


def check(record, current_batch, now=None):
    now = now or datetime.now(timezone.utc)
    if not record or not record.get("accepted"):
        return {"counts": False, "why": "no accepted approval"}
    if fingerprint(current_batch) != record["fingerprint"]:
        return {"counts": False, "why": "the list changed after approval, so the old yes does not count"}
    if now > datetime.fromisoformat(record["expires_at"]):
        return {"counts": False, "why": "the approval is more than 3 days old"}
    return {"counts": True, "why": "same list, approved by a person, within 3 days"}
