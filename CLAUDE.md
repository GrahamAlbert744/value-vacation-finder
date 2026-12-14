# Value Vacation Finder

A monthly, connector-driven scan for best-value vacations for Graham and Anjali (from
Boston; some trips add their child or one set of parents). Decision support only:
**never books, pays or holds anything.**

- **Why it exists:** `intent.md` (read it first)
- **Purpose card and hypotheses:** top of `README.md`
- **Method:** `../standards/research-lifecycle.md`

## How the monthly scan works
1. `config/targets.yaml` lists the places, each with a `trip_type`. The `trip_types` block
   sets each type's party, look-ahead, season months and lodging filters. Anjali's four
   types (2026-12-13) are scanned in full every month, 2 date windows per place:
   `family_atlantic` (2 adults + child), `southeast_asia_long`, `active_ski` (cross-country),
   `all_inclusive` (4 adults, 2 rooms). The earlier list (Europe cities, other Southeast Asia,
   short trips) rotates 6 places a month, 1 window each.
2. `prompts/monthly_scan.md` is the routine. The local scheduled task "Monthly vacation value
   scan" fires every Friday at 8 AM; `scripts/2026-12-13_is_scan_day.py` lets it continue
   only on the Friday nearest the last day of the month. To force a run, create
   `data/run_now.txt` and press Run now on the task, or open a session here and say
   "run prompts/monthly_scan.md, skip step 0".
3. The connectors return prices, and Claude writes one JSON row per candidate to
   `data/runs/YYYY-MM-DD_raw.json`.
4. `python scripts/2026-12-09_score_weekly_scan.py data/runs/<date>_raw.json` (name kept from
   the weekly era) adds up the totals, compares each with the same trip type this run and with
   that place's history for the same party in `data/history.csv`, writes
   `data/runs/<date>.csv`, updates the history (a re-run replaces its own rows) and renders
   `data/site/index.html`.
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
- `prompts/monthly_scan.md`: the routine prompt
- `scripts/`: dated scripts (see `scripts/README.md`)
- `src/value_vacation_finder/benchmarking/fair_value.py`: discount and label helpers, reused by the scoring script
- `data/runs/`, `data/history.csv`: scan output (git-ignored, because the repo is public)
- `references/`: connector inventory, Artifact slug
- `archive/`: the earlier Phase 1–7 manual pipeline (prompts, docs, scripts, 150-city watchlist). History only.

## Rules
- A candidate is valid only if its origin, destination, dates, party (from its trip type),
  currency (USD) and run ID all match between the flight and the lodging.
- Quality floor: lodging rated at least 4.0 / 5 and no basic economy. At most 1 stop, unless
  nonstop is unavailable or 1 stop is far worse. Exception (Decisions 002, 003): a trip type with
  `flights.basic_fare_with_bag_fee: true` (Atlantic Canada, all-inclusives) may use a basic fare when the
  connector lists its bag fee, which is added to the price.
- Don't call a trip "undervalued" until its place has 3 or more past runs. Before then the
  label is `low confidence` and the row shows only the raw total.
- Never invent a price. If a connector fails, record the failure in the row
  (`status: connector_failed`) and move on.
- Never put personal data in URLs. Booking links come straight from connector results.
- Use at most about 110 connector calls per monthly run, Anjali's trip types first.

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
