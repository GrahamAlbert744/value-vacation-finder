# value-vacation-finder/scripts

Each script's header gives its purpose, date, inputs, outputs and how to run it.

| Script | Purpose |
|---|---|
| `2026-12-09_score_weekly_scan.py` | Score one scan (`data/runs/<date>_raw.json`; name kept from the weekly era, now used monthly): totals, comparison with the same trip type this run and with price history for the same party, ranking. Updates `data/history.csv` and renders `data/site/index.html` from `templates/vacation_list.html`, one board section per trip type |
| `2026-12-13_preview_page.py` | Renders the page for a raw scan file (even one still being written) to `data/preview/index.html`, scoring in memory; never writes the history or `data/site/` |
| `2026-12-13_is_scan_day.py` | Prints `scan <month>` on the Friday nearest a month's last day, else `skip`; the Friday scheduled task runs it first |
| `2026-12-13_append_raw_row.py` | `python scripts/2026-12-13_append_raw_row.py <raw.json> <row.json>`: appends one scan row (a JSON object) to a raw scan file, creating it if missing; used during a scan so each row is saved as soon as it is priced |
| `2026-12-13_replace_raw_rows.py` | `python scripts/2026-12-13_replace_raw_rows.py <raw.json> <updates.json>`: replaces the row for each place + depart date with re-priced fields (same run ID), failing if a row isn't matched exactly once; used to re-price Atlantic Canada under Decision 002 |
| `2026-12-09_archive_phase7_pipeline.sh` | One-off: moved the Phase 1–7 pipeline into `archive/` (moves only) |
| `2026-12-09_refresh_context_files.sh` | One-off: regenerated this repo's `CONTEXT.md` files and stale folder `CLAUDE.md` files with the hub generator after the archive |

The Phase 1–7 pipeline scripts (validate, flatten, build CSV, readiness, draft scoring,
manifest) are in `archive/scripts/`.
