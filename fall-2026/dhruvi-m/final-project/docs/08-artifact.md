# 08 · Artifact: how to run the working system
Everything is in this folder; commands are in the [README](../README.md#exact-commands-from-a-fresh-clone).

1. `PYTHONPATH=agent python3 -m unittest discover -s tests -v`: 18 tests, no internet needed.
2. `python3 agent/radar.py run`: a live run (internet). Prints boards, new/gone counts, the shortlist split, requests used, and why it stopped. Writes `out/<run>/` and updates `state/seen.json`.
3. `python3 agent/radar.py review`: shows up to 10 READY jobs with title, company, location, liveness, sponsorship and CPT, and the batch fingerprint.
4. `python3 agent/radar.py approve --approver "<name>" --fingerprint <fp>`: a person approves; refused for the agent's own name or a wrong fingerprint.
5. `python3 agent/radar.py check`: the approval stops counting if the list changed or it is more than 3 days old.
6. To see a failed board handled safely: `python3 agent/radar.py run --break-board palantir` (SEEDED: points at a board that does not exist; its remembered jobs become NOT_YET, never "gone").
