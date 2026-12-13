# value-vacation-finder: context

As of 2026-12-13. Monthly scan of flight + lodging deals for Anjali's four trip types (with our child in Atlantic Canada, long Southeast Asia trips, cross-country skiing, all-inclusives with parents) plus a rotating earlier list; see `intent.md`.

Question, hypotheses and status are on the **Purpose card** in `README.md`. Rules are in `CLAUDE.md`.

**Data flow:** Friday scheduled task → `scripts/2026-12-13_is_scan_day.py` (month-end Friday only) → `prompts/monthly_scan.md` → Expedia + Tripadvisor connectors → `data/runs/<date>_raw.json` → `scripts/2026-12-09_score_weekly_scan.py` → `data/history.csv` + `data/site/index.html` → Artifact "Vacation value list"

**Folder map** (each main folder has its own `CLAUDE.md` rules and `CONTEXT.md`):
- `archive/`: retired work (history only)
- `config/`: YAML settings
- `data/`: data (gitignored)
- `docs/`: documentation
- `prompts/`: versioned prompt library
- `references/`: dictionaries and source catalogs
- `scripts/`: entry points and dated one-offs
- `src/`: importable code
- `templates/`: page templates filled by scripts
- `tests/`: pytest suite

Layout standard: `../standards/claude-context-layers.md` (ccds v2 with context overrides).
