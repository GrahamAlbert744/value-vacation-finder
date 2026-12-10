# Value Vacation Finder

A weekly, connector-driven scan for best-value vacations for Graham and Anjali (2 adults,
from Boston). Decision support only: **never books, pays or holds anything.**

- **Why it exists:** `intent.md` (read it first)
- **Purpose card and hypotheses:** top of `README.md`
- **Method:** `../standards/research-lifecycle.md`

## How the weekly scan works
1. `config/targets.yaml` lists the places, in tiers (primary / short / later). Each week's
   run covers about 8 primary places (rotating) and 2 short trips, with 2 date windows each,
   2–9 months ahead.
2. `prompts/weekly_scan.md` is the routine. It runs every Sunday morning as a local
   scheduled task (desktop app, `scheduled-tasks` connector). To run it by hand, open a
   session in this folder and say "run prompts/weekly_scan.md".
3. The connectors return prices, and Claude writes one JSON row per candidate to
   `data/runs/YYYY-MM-DD_raw.json`.
4. `python scripts/2026-12-09_score_weekly_scan.py data/runs/<date>_raw.json` adds up the
   totals and compares each one with that place's rolling median in `data/history.csv`. It
   writes `data/runs/<date>.csv` and `data/runs/<date>_page.json`, and appends to the history.
5. Claude republishes the stable Artifact **"Vacation value list"**. Its slug is in
   `references/artifact.md`, together with the base version from the last publish.

## Connectors (full inventory in `references/connectors.md`)
| Use | Connector | Status |
|---|---|---|
| Flights | Expedia `search_flights` | connected |
| Lodging (value-sorted, reviews) | Tripadvisor `search_hotels` (BEST_VALUE), `compare_hotels` | connected |
| Lodging (deals) | Expedia `search_hotels` (`discounted_only`) | connected |
| Flight and hotel deal alerts | SlickTrip | to connect |
| Lodging cross-check | Booking.com, Brek | to connect |
| Activities, safari and gorilla tours | Viator | to connect |
| Free dates | Google Calendar | connected |

Skyscanner, Kayak and Google Flights have no connector (checked 2026-12-09). Never use
connectors that book or take payment (LetsFG, AUTONOMAD, Otto).

## Layout
- `intent.md`, `README.md`, `CLAUDE.md`: purpose and orientation
- `config/targets.yaml`: target places; `config/traveler_profile.yaml`: party, trip lengths, quality floor
- `prompts/weekly_scan.md`: the routine prompt
- `scripts/`: dated scripts (see `scripts/README.md`)
- `src/value_vacation_finder/benchmarking/fair_value.py`: discount and label helpers, reused by the scoring script
- `data/runs/`, `data/history.csv`: scan output (git-ignored, because the repo is public)
- `references/`: connector inventory, Artifact slug
- `archive/`: the earlier Phase 1–7 manual pipeline (prompts, docs, scripts, 150-city watchlist). History only.

## Rules
- A candidate is valid only if its origin, destination, dates, travelers (2 adults),
  currency (USD) and run ID all match between the flight and the lodging.
- Quality floor: lodging rated at least 4.0 / 5 and no basic economy. At most 1 stop, unless
  nonstop is unavailable or 1 stop is far worse.
- Don't call a trip "undervalued" until its place has 3 or more past runs. Before then the
  label is `low confidence` and the row shows only the raw total.
- Never invent a price. If a connector fails, record the failure in the row
  (`status: connector_failed`) and move on.
- Never put personal data in URLs. Booking links come straight from connector results.
- Use at most about 60 connector calls per weekly run.

## Session routine (applies to all Research_Projects)
- Save every script to `scripts/YYYY-MM-DD_<desc>.*` with a header, list it in
  `scripts/README.md`, and only then run it.
- Log errors and fixes in `../docs/lessons_log.md`, and the session in `../docs/session_log.md`.
- At the end of a session, check this file and `README.md` for anything stale, then commit and push.

## Commands
```powershell
python -m venv .venv; .venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
python scripts/2026-12-09_score_weekly_scan.py data/runs/<date>_raw.json
```
