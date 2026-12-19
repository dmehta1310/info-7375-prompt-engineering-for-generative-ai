"""Ghost-Job Trust Radar: the agent loop.

  python3 agent/radar.py run [--break-board palantir]    observe -> decide -> act -> record -> stop
  python3 agent/radar.py review                          show the next batch (max 10) and its fingerprint
  python3 agent/radar.py approve --approver NAME --fingerprint FP
  python3 agent/radar.py check                           does the saved approval still count?

Loop: OBSERVE each board's list (policy-checked GET) -> DECIDE relevance (my JS3 filter) -> ACT: per-posting
liveness lookup, sponsorship lookup (my name rule), CPT gate (my timeline_gate.py) -> RECORD trace, memory,
shortlist -> STOP on: budget exhausted, CPT gate fail, or all candidates checked. Never "the model said done":
there is no model in the loop.
"""
import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boards as B          # noqa: E402
import gate                 # noqa: E402
import memory               # noqa: E402
import relevance            # noqa: E402
import sponsor              # noqa: E402
import timeline_gate        # noqa: E402
from policy import BudgetExhausted, Policy, PolicyError   # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BUDGET = json.loads((ROOT / "config" / "budget.json").read_text())
JS4_STATE = ROOT.parent / "js4-plan-evidence-memory" / "state" / "seen.json"
PERSONA = json.loads((ROOT / "config" / "persona.json").read_text())


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def run(break_board=None, policy=None):
    rid = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H%M%SZ") + ("_SEEDED-break-" + break_board if break_board else "_LIVE")
    out = ROOT / "out" / rid
    (out / "raw").mkdir(parents=True, exist_ok=True)
    pol = policy or Policy(BUDGET["max_requests"])
    t0 = time.time()
    trace = {"run": rid, "started": now(), "budget": BUDGET, "steps": [], "stopped_because": None}
    step = lambda **kw: trace["steps"].append(dict(kw, at=now()))

    # CPT gate first: it does not depend on any posting (my timeline_gate.py; inputs are the fictional persona's)
    cpt = timeline_gate.evaluate_timeline(PERSONA["cpt_end_date"], PERSONA["hiring_lag_weeks"])
    step(phase="decide", what="CPT timeline gate", result=cpt["result"])
    if cpt["result"] != "pass":
        trace["stopped_because"] = "CPT timeline gate failed: no hire could finish before the CPT end date"
        return finish(out, trace, [], pol, {}, cpt)

    # OBSERVE
    postings, board_status = [], {}
    for b, info in B.BOARDS.items():
        url = info["list"].replace(f"/{b}", f"/{b}-board-that-does-not-exist", 1) if b == break_board else info["list"]
        try:
            st, body = pol.get(url)
        except (BudgetExhausted, PolicyError) as e:
            board_status[b] = f"not collected: {e}"
            step(phase="observe", board=b, result=board_status[b])
            continue
        board_status[b] = st
        if st == 200:
            (out / "raw" / f"{b}.json").write_bytes(body)
            got = B.parse(b, body)
            postings += got
            step(phase="observe", board=b, http=st, postings=len(got))
        else:
            step(phase="observe", board=b, http=st, result="board failed: its postings are NOT_YET, never 'gone'")

    # RECORD memory diff (only boards that answered 200 can make a posting 'gone')
    mem = memory.read()
    if mem["version"] == 0 and JS4_STATE.exists():     # first run: memory v1 = my JS4 memory from 2026-12-06 (labeled)
        old = json.loads(JS4_STATE.read_text())["postings"]
        memory.write({"postings": {k: dict(v, source=f"JS4 memory, run of 2026-12-06 ({v.get('source', '')})") for k, v in old.items()},
                      "seeded_from": "../js4-plan-evidence-memory/state/seen.json"}, 0)
        mem = memory.read()
        step(phase="record", what="memory v1 seeded from my JS4 memory (2026-12-06)", postings=len(mem["postings"]))
    seen_before = mem["postings"]
    ok = {b for b, s in board_status.items() if s == 200}
    today = {f"{p['board']}:{p['id']}": p for p in postings}
    new = [k for k in today if k not in seen_before]
    gone = [k for k in seen_before if k.split(":")[0] in ok and k not in today
            and not str(seen_before[k].get("status", "")).startswith("not listed")]   # fix: do not re-count jobs already gone
    step(phase="record", what="memory diff", new=len(new), gone=len(gone), boards_ok=sorted(ok))

    # DECIDE relevance, then ACT on each candidate
    rows = sponsor.load()
    sponsor_cache, shortlist = {}, []
    cands = [p for p in postings if relevance.judge(p)["verdict"] == "relevant"]
    for b in B.BOARDS:      # postings remembered from a FAILED board: shown as NOT_YET, not dropped, not 'gone'
        if b not in ok:
            for k, v in seen_before.items():
                if k.startswith(b + ":") and relevance.judge({"title": v.get("title", ""), "location": v.get("location", ""), "text": ""})["verdict"] == "relevant":
                    cands.append({"board": b, "id": k.split(":")[1], "title": v["title"], "company": B.BOARDS[b]["company"],
                                  "location": v["location"], "text": "", "from_memory": True})
    step(phase="decide", what="relevance (JS3 filter v2)", candidates=len(cands))
    for p in cands:
        if time.time() - t0 > BUDGET["max_seconds"]:
            trace["stopped_because"] = f"time budget of {BUDGET['max_seconds']} s used up"
            break
        j = {k: p[k] for k in ("board", "id", "title", "company", "location")}
        j["us"] = relevance.location_us(p["location"])
        one = B.BOARDS[p["board"]]["one"]
        if p.get("from_memory"):
            j["liveness_http"], j["liveness_source"] = None, "board failed today; not checked"
        elif one:
            try:
                st, _ = pol.get(one.format(id=p["id"]))
                j["liveness_http"], j["liveness_source"] = st, f"per-posting lookup {now()}"
            except BudgetExhausted:
                trace["stopped_because"] = f"request budget of {BUDGET['max_requests']} used up"
                j["liveness_http"], j["liveness_source"] = None, "not checked: budget used up"
                shortlist.append(finish_job(j, p, rows, sponsor_cache, cpt))
                break
        else:
            j["liveness_http"], j["liveness_source"] = 200, "listed in today's board response (no per-posting endpoint)"
        shortlist.append(finish_job(j, p, rows, sponsor_cache, cpt))
        step(phase="act", posting=f"{j['board']}:{j['id']}", liveness=j["liveness_http"],
             sponsorship=j["sponsorship"]["result"], decision=gate.job_decision(j))
    if not trace["stopped_because"]:
        trace["stopped_because"] = "all candidates checked"

    # RECORD memory (my approval is not needed for memory; the gate is about acting on the shortlist)
    newmem = {"postings": {**{k: dict(v, status=f"not listed in {rid}") for k, v in seen_before.items() if k in gone},
                           **{k: v for k, v in seen_before.items() if k.split(":")[0] not in ok},
                           **{k: {"title": p["title"], "location": p["location"], "relevant": relevance.judge(p)["verdict"] == "relevant",
                                  "source": f"run {rid}"} for k, p in today.items()}}}
    v = memory.write(newmem, mem["version"])
    step(phase="record", what="memory written", version=v)
    return finish(out, trace, shortlist, pol, board_status, cpt, new=new, gone=gone)


def finish_job(j, p, rows, cache, cpt):
    if p["company"] not in cache:
        cache[p["company"]] = sponsor.lookup(p["company"], rows)
    j["sponsorship"] = cache[p["company"]]
    j["cpt"] = cpt["result"]
    j["posting_text_is_data"] = True
    return j


def finish(out, trace, shortlist, pol, board_status, cpt, new=(), gone=()):
    trace["finished"] = now()
    trace["requests_used"] = pol.used
    trace["policy_log"] = pol.log
    order = {"READY": 0, "SOMEONE_ELSE": 1, "NOT_YET": 2, "NO": 3}
    shortlist.sort(key=lambda j: (order[gate.job_decision(j)], j["board"], j["title"]))
    (out / "trace.json").write_text(json.dumps(trace, indent=1))
    (out / "shortlist.json").write_text(json.dumps(shortlist, indent=1))
    (ROOT / "out" / "LATEST").write_text(out.name)
    counts = {}
    for j in shortlist:
        counts[gate.job_decision(j)] = counts.get(gate.job_decision(j), 0) + 1
    print(f"run {out.name}: boards {board_status}; CPT gate {cpt['result']}; {len(new)} new, {len(gone)} gone; "
          f"{len(shortlist)} on shortlist {counts}; requests {pol.used}/{BUDGET['max_requests']}; stopped: {trace['stopped_because']}")
    return out


def latest_shortlist():
    rid = (ROOT / "out" / "LATEST").read_text().strip()
    return rid, json.loads((ROOT / "out" / rid / "shortlist.json").read_text())


def review():
    rid, sl = latest_shortlist()
    ready = [j for j in sl if gate.job_decision(j) == "READY"]
    held = [j for j in sl if gate.job_decision(j) != "READY"]
    bs = gate.batches(ready)
    print(f"run {rid}: {len(ready)} READY, {len(held)} held back by the gate; showing batch 1 of {max(len(bs), 1)} (max {gate.BATCH})")
    for j in held:
        print(f"  HELD  {gate.job_decision(j):12} {j['company']:9} {j['title'][:45]:45} | {j['location'][:30]}")
    if not bs:
        print("nothing to approve")
        return
    for i, j in enumerate(bs[0], 1):
        s = j["sponsorship"]
        print(f"  {i:2}. {j['company']:9} {j['title'][:45]:45} | {j['location'][:30]:30} | live: HTTP {j['liveness_http']} | "
              f"sponsorship: {s['result']} {s.get('matched_row', '')} approvals {s.get('approvals', '-')} | CPT: {j['cpt']}")
    print(f"\nfingerprint of this batch: {gate.fingerprint(bs[0])}")
    print("to approve, a PERSON types:  python3 agent/radar.py approve --approver <your name> --fingerprint <the fingerprint above>")


def approve(approver, fp):
    rid, sl = latest_shortlist()
    batch = gate.batches([j for j in sl if gate.job_decision(j) == "READY"])[0]
    rec = gate.approve(batch, approver, fp)
    rec["run"] = rid
    (ROOT / "state").mkdir(exist_ok=True)
    if rec["accepted"]:
        (ROOT / "state" / "approval.json").write_text(json.dumps(rec, indent=1))
    print(json.dumps({k: rec[k] for k in rec if k != "items"}, indent=1))


def check():
    rid, sl = latest_shortlist()
    p = ROOT / "state" / "approval.json"
    rec = json.loads(p.read_text()) if p.exists() else None
    batch = gate.batches([j for j in sl if gate.job_decision(j) == "READY"])[0]
    print(json.dumps(gate.check(rec, batch), indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "review", "approve", "check"])
    ap.add_argument("--break-board")
    ap.add_argument("--approver")
    ap.add_argument("--fingerprint")
    a = ap.parse_args()
    {"run": lambda: run(a.break_board), "review": review, "approve": lambda: approve(a.approver, a.fingerprint),
     "check": check}[a.cmd]()
