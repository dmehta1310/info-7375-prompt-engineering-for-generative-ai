import json
import time
import re
import hashlib
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

BOARDS = {
    "stripe": "https://boards-api.greenhouse.io/v1/boards/stripe/jobs?content=true",
    "palantir": "https://api.lever.co/v0/postings/palantir?mode=json",
    "linear": "https://api.ashbyhq.com/posting-api/job-board/linear"
}

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

opener = urllib.request.build_opener(NoRedirect())

def now():
    return datetime.now(timezone.utc).isoformat()

run_id = datetime.now(timezone.utc).strftime(
    "%Y-%m-%dT%H%M%S%fZ"
)
OUT = ROOT / "out" / (run_id + "_LIVE")
OUT.mkdir(parents=True)

trace = []
start = time.monotonic()

def fetch(board, phase):
    remaining = 60 - (time.monotonic() - start)

    if len(trace) >= 10 or remaining <= 0:
        return None

    record = {
        "board": board,
        "phase": phase,
        "url": BOARDS[board],
        "time": now()
    }

    try:
        request = urllib.request.Request(
            BOARDS[board],
            headers={"User-Agent": "JS5-coursework"},
            method="GET"
        )

        with opener.open(
            request, timeout=min(8, remaining)
        ) as response:
            raw = response.read()
            record["status"] = response.status

        data = json.loads(raw)
        jobs = data["jobs"] if isinstance(data, dict) else data

        if not isinstance(jobs, list):
            raise ValueError("Unexpected response format")

        path = OUT / f"{board}_{phase}.json"
        path.write_bytes(raw)

        record["count"] = len(jobs)
        record["file"] = path.name
        record["success"] = True

        return jobs

    except Exception as exc:
        record["success"] = False
        record["error"] = str(exc)
        return None

    finally:
        trace.append(record)

def digest(job):
    raw = json.dumps(
        job, sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False
    ).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()

def normalize(board, job):
    if board == "stripe":
        title = job.get("title")
        location = (job.get("location") or {}).get("name")
        url = job.get("absolute_url")
    elif board == "palantir":
        title = job.get("text")
        location = (job.get("categories") or {}).get("location")
        url = job.get("hostedUrl")
    else:
        title = job.get("title")
        location = job.get("location")
        url = job.get("jobUrl")

    return {
        "id": str(job.get("id") or ""),
        "board": board,
        "title": title or "",
        "location": location or "",
        "url": url or "",
        "content_hash": digest(job),
        "authorization": "unknown"
    }

def save(name, data):
    (OUT / name).write_text(
        json.dumps(data, indent=2)
    )

results = []
candidates = []

for board in BOARDS:
    jobs = fetch(board, "collection")

    if jobs is None:
        print(board, "DEFER: source unavailable")
        continue

    print(board, "collected:", len(jobs))

    for raw in jobs:
        job = normalize(board, raw)

        if not re.search(
            r"\b(analyst|data scientist|data science|analytics)\b",
            job["title"], re.I
        ):
            job["decision"] = "REFUSE"
            job["reason"] = "Outside title screening rule"
        else:
            job["decision"] = "DEFER"
            job["reason"] = "Human eligibility review required"
            candidates.append(job)

        results.append(job)

review_queue = candidates[:5]

for board in sorted({j["board"] for j in review_queue}):
    fresh = fetch(board, "verification")

    for job in review_queue:
        if job["board"] != board:
            continue

        if fresh is None:
            job["verification"] = "UNKNOWN"
            continue

        matches = [
            raw for raw in fresh
            if str(raw.get("id") or "") == job["id"]
            and job["id"]
        ]

        if len(matches) != 1:
            job["verification"] = "NOT_CONFIRMED"
        elif digest(matches[0]) != job["content_hash"]:
            job["verification"] = "CHANGED"
        else:
            job["verification"] = "MATCHED_FRESH_RESPONSE"

summary = {
    "mode": "live",
    "collected": len(results),
    "title_candidates": len(candidates),
    "review_queue": len(review_queue),
    "refused": sum(j["decision"] == "REFUSE" for j in results),
    "deferred": sum(j["decision"] == "DEFER" for j in results),
    "approved": 0,
    "requests": len(trace),
    "elapsed_seconds": round(time.monotonic() - start, 2)
}

save("results.json", results)
save("review_queue.json", review_queue)
save("trace.json", trace)
save("summary.json", summary)

(ROOT / "out" / "LATEST").write_text(OUT.name)

print(json.dumps(summary, indent=2))
print("Evidence directory:", OUT)
print("No jobs approved or applications submitted.")
