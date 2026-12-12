import hashlib
import json
from datetime import datetime, timezone, timedelta

REVIEWER = "Dhruvi Mehta"
BOARDS = {"stripe", "palantir", "linear"}
MAX_JOBS = 5


def now():
    return datetime.now(timezone.utc)


def serialize(proposal):
    return json.dumps(
        proposal, sort_keys=True,
        separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")


def fingerprint(proposal):
    return hashlib.sha256(serialize(proposal)).hexdigest()


def make_proposal(jobs, mode="synthetic"):
    created = now()
    return {
        "persona": "Priya Nair",
        "scope": sorted(BOARDS),
        "action": "shortlist_only",
        "mode": mode,
        "created_at": created.isoformat(),
        "expires_at": (created + timedelta(hours=24)).isoformat(),
        "jobs": jobs
    }


def evaluate_job(job):
    if job.get("board") not in BOARDS:
        return "REFUSE", "Board outside approved scope"

    if job.get("live") is False:
        return "REFUSE", "Posting is dead"

    if job.get("us_location") is False:
        return "REFUSE", "Location mismatch"

    if job.get("relevant") is False:
        return "REFUSE", "Role mismatch"

    auth = job.get("authorization")

    if auth == "mismatch":
        return "REFUSE", "Authorization mismatch"

    if auth == "conflicting":
        return "ESCALATE", "Conflicting eligibility evidence"

    if auth != "compatible":
        return "DEFER", "Authorization unclear"

    required = ["id", "title", "board", "location",
                "url", "evidence", "content_hash"]

    if not all(job.get(k) for k in required):
        return "DEFER", "Missing evidence"

    for field in ["live", "us_location", "relevant"]:
        if job.get(field) is not True:
            return "DEFER", f"Unverified {field}"

    return "ELIGIBLE", "Ready for human review"


def gate(proposal, approval, current_time=None):
    current_time = current_time or now()

    try:
        if proposal["action"] != "shortlist_only":
            return "REFUSE", "Action outside scope"

        if set(proposal["scope"]) != BOARDS:
            return "REFUSE", "Scope mismatch"

        if proposal["persona"] != "Priya Nair":
            return "REFUSE", "Persona mismatch"

        if proposal["mode"] not in {"synthetic", "live"}:
            return "REFUSE", "Invalid run mode"

        if proposal["mode"] == "live":
            return "DEFER", "Live approval disabled by owner release decision"

        created = datetime.fromisoformat(proposal["created_at"])
        expiry = datetime.fromisoformat(proposal["expires_at"])

        if expiry != created + timedelta(hours=24):
            return "REFUSE", "Invalid expiry"

        if not created <= current_time < expiry:
            return "DEFER", "Proposal expired or not yet valid"

        jobs = proposal["jobs"]

        if not jobs or len(jobs) > MAX_JOBS:
            return "DEFER", "Attention budget violation"

        for job in jobs:
            decision, reason = evaluate_job(job)
            if decision != "ELIGIBLE":
                return decision, reason

        if not approval:
            return "DEFER", "Human approval required"

        if approval.get("reviewer") != REVIEWER:
            return "REFUSE", "Unauthorized reviewer"

        if approval.get("revoked") is not False:
            return "REFUSE", "Approval revoked or invalid"

        if approval.get("fingerprint") != fingerprint(proposal):
            return "REFUSE", "Fingerprint mismatch"

        if approval.get("decision") != "APPROVE":
            return "DEFER", "Not explicitly approved"

        approved_at = datetime.fromisoformat(
            approval["approved_at"]
        )

        if not created <= approved_at <= current_time < expiry:
            return "REFUSE", "Invalid approval timestamp"

        return "APPROVE", "Approved shortlist only"

    except (KeyError, TypeError, ValueError, AttributeError):
        return "DEFER", "Malformed proposal or approval"
