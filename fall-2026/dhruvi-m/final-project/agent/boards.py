"""The three boards the agent watches, and how to read each one's postings."""
import html
import json
import re

BOARDS = {
    "stripe": {"company": "Stripe", "ats": "greenhouse",
               "list": "https://boards-api.greenhouse.io/v1/boards/stripe/jobs?content=true",
               "one": "https://boards-api.greenhouse.io/v1/boards/stripe/jobs/{id}"},
    "palantir": {"company": "Palantir", "ats": "lever",
                 "list": "https://api.lever.co/v0/postings/palantir?mode=json",
                 "one": "https://api.lever.co/v0/postings/palantir/{id}"},
    "linear": {"company": "Linear", "ats": "ashby",
               "list": "https://api.ashbyhq.com/posting-api/job-board/linear",
               "one": None},   # Ashby has no public per-posting endpoint: liveness = listed today
}


def clean(t):
    t = html.unescape(html.unescape(t or ""))
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


def parse(board, body):
    data = json.loads(body)
    jobs = data["jobs"] if isinstance(data, dict) and "jobs" in data else data
    out = []
    for j in jobs:
        if board == "stripe":
            t, loc, txt = j.get("title"), (j.get("location") or {}).get("name"), j.get("content")
        elif board == "palantir":
            t, loc = j.get("text"), (j.get("categories") or {}).get("location")
            txt = j.get("descriptionPlain") or ""
        else:
            t, loc, txt = j.get("title"), j.get("location"), j.get("descriptionPlain") or j.get("descriptionHtml")
        out.append({"board": board, "id": str(j.get("id")), "title": t or "", "company": BOARDS[board]["company"],
                    "location": loc or "", "text": clean(txt)})
    return out
