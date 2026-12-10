# value-vacation-finder/scripts

Each script's header gives its purpose, date, inputs, outputs and how to run it.

| Script | Purpose |
|---|---|
| `2026-12-09_score_weekly_scan.py` | Score one weekly scan (`data/runs/<date>_raw.json`): totals, comparison with similar trips and with price history, ranking. Appends to `data/history.csv` and renders `data/site/index.html` from `templates/vacation_list.html` |
| `2026-12-09_archive_phase7_pipeline.sh` | One-off: moved the Phase 1–7 pipeline into `archive/` (moves only) |
| `2026-12-09_refresh_context_files.sh` | One-off: regenerated this repo's `CONTEXT.md` files and stale folder `CLAUDE.md` files with the hub generator after the archive |

The Phase 1–7 pipeline scripts (validate, flatten, build CSV, readiness, draft scoring,
manifest) are in `archive/scripts/`.
