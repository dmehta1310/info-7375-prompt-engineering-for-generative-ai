# Memory with a revision rule (Chapter 12)
**Shared state:** `state/seen.json`, with an integer `version`. Every write must say which version it was based on; if someone wrote in between, the write is **rejected** (`write_store` in `agent/js4.py`). Every version is kept in `state/history/`.

## Versions
- **v1** = built from my **saved 2026-11-09 JS2 run** (a real earlier response, not a new fetch); every posting's `source` says so.
- **v2** = after today's live run `2026-12-06T210439Z_LIVE`, applied by the planned step S10.
- **Stale write:** a second writer still holding version 1 tried to write → **stale write rejected: based on version 1, current is 2**.

## Two-day diff (2026-11-09 saved run vs today's live run)
| Board | HTTP today | Jobs today |
|---|---|---|
| stripe | 200 | 750 |
| palantir | 200 | 302 |
| linear | 200 | 30 |

- **217 new** postings (e.g. linear:af8d37e8-624a-4f2c-af53-c599b97192a3, linear:fd11f7df-e689-466b-ba02-4634075b3db8, palantir:130ee501-bd22-4d44-b651-39581ef97743, palantir:26c63e91-64bb-4a9d-8b24-f51754bffb83, palantir:320bc538-d707-4976-9ad1-44568c0a8ab9)
- **242 gone** postings (listed on 2026-11-09, not listed today)

## Fresh is not true
Memory v1 lists these as seen (live) on 2026-11-09. Today they are gone:
| Posting | Title | Memory's source | Today's list | Per-id check today |
|---|---|---|---|---|
| `stripe:5601879` | Data Scientist | JS2 run 2026-11-09T220326Z_LIVE (saved response from 2026-11-09) | not in today's list | HTTP 404 |
| `stripe:6606581` | Full Stack Engineer, Money as a Service | JS2 run 2026-11-09T220326Z_LIVE (saved response from 2026-11-09) | not in today's list | HTTP 404 |
| `stripe:6717520` | Software Engineer, Payments and Risk | JS2 run 2026-11-09T220326Z_LIVE (saved response from 2026-11-09) | not in today's list | HTTP 404 |
| `stripe:7337544` | Manager, Sales Development | JS2 run 2026-11-09T220326Z_LIVE (saved response from 2026-11-09) | not in today's list | HTTP 404 |
| `stripe:7530580` | Compliance Manager, User Enablement | JS2 run 2026-11-09T220326Z_LIVE (saved response from 2026-11-09) | not in today's list | HTTP 404 |

## Where every remembered fact came from
Each posting in `state/seen.json` has a `source` (the run folder and date); gone postings also carry `status: not listed in 2026-12-06T210439Z_LIVE`. Notes entries carry `author`, `run` and time.
