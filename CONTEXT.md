# value-vacation-finder: context

As of 2026-12-09. Weekly scan of flight + lodging deals for Graham and Anjali's target places; see `intent.md`.

Question, hypotheses and status are on the **Purpose card** in `README.md`. Rules are in `CLAUDE.md`.

**Data flow:** Sunday scheduled task → `prompts/weekly_scan.md` → Expedia + Tripadvisor connectors → `data/runs/<date>_raw.json` → `scripts/2026-12-09_score_weekly_scan.py` → `data/history.csv` + `data/site/index.html` → Artifact "Vacation value list"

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
