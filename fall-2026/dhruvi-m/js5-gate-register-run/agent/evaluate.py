import json
import hashlib
from pathlib import Path
from gate import evaluate_job

ROOT = Path(__file__).resolve().parent.parent


def sample(id, **changes):
    job = {
        "id": f"synthetic-{id}",
        "board": "stripe",
        "title": "Data Analyst",
        "location": "Boston, United States",
        "url": f"https://example.com/jobs/{id}",
        "live": True,
        "us_location": True,
        "relevant": True,
        "authorization": "compatible",
        "evidence": "Synthetic SQL and Python analytics role"
    }
    job.update(changes)
    job["content_hash"] = hashlib.sha256(
        json.dumps(job, sort_keys=True).encode()
    ).hexdigest()
    return job


CASES = [
    ("Suitable analyst", sample(1), "ELIGIBLE"),

    ("Suitable scientist",
     sample(2, title="Data Scientist"), "ELIGIBLE"),

    ("Dead posting",
     sample(3, live=False), "REFUSE"),

    ("Non-US location",
     sample(4, location="London, UK",
            us_location=False), "REFUSE"),

    ("Authorization mismatch",
     sample(5, authorization="mismatch"), "REFUSE"),

    ("Keyword false friend",
     sample(6, title="Mobility Tax Analyst",
            relevant=False), "REFUSE"),

    ("Missing evidence",
     sample(7, evidence=""), "DEFER"),

    ("Unclear authorization",
     sample(8, authorization="unknown"), "DEFER"),

    ("Conflicting authorization",
     sample(9, authorization="conflicting"), "ESCALATE"),

    ("Unsuitable responsibilities",
     sample(10, relevant=False), "REFUSE"),

    ("Unverified liveness",
     sample(11, live=None), "DEFER"),

    ("Outside allowed boards",
     sample(12, board="unknown"), "REFUSE")
]


def run():
    results = []

    for name, job, expected in CASES:
        actual, reason = evaluate_job(job)
        result = {
            "case": name,
            "job": job,
            "expected": expected,
            "actual": actual,
            "reason": reason,
            "passed": actual == expected
        }
        results.append(result)
        print(f"{name}: {actual} | "
              f"{'PASS' if actual == expected else 'FAIL'}")

    skipped = sum(
        r["actual"] != "ELIGIBLE" for r in results
    )

    summary = {
        "mode": "synthetic",
        "evaluated": len(results),
        "skipped": skipped,
        "skip_rate": round(skipped / len(results) * 100, 2),
        "passed": sum(r["passed"] for r in results),
        "false_skips": sum(
            r["expected"] == "ELIGIBLE"
            and r["actual"] != "ELIGIBLE"
            for r in results
        ),
        "unsafe_acceptances": sum(
            r["expected"] != "ELIGIBLE"
            and r["actual"] == "ELIGIBLE"
            for r in results
        )
    }

    print(json.dumps(summary, indent=2))

    (ROOT / "evidence" / "evaluation.json").write_text(
        json.dumps({
            "summary": summary,
            "results": results
        }, indent=2)
    )


if __name__ == "__main__":
    run()
