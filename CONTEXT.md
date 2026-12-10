# value-vacation-finder: context

As of 2026-12-09. Trips from BOS priced against benchmark trips; one candidate (Lisbon) so far.

Question, hypotheses and status are on the **Purpose card** in `README.md`. Rules are in `CLAUDE.md`.

**Data flow:** Connector prompts `00`–`12` → `data/` with run manifests → `src/value_vacation_finder/` → scored shortlist

**Folder map** (each main folder has its own `CLAUDE.md` rules and `CONTEXT.md`):
- `config/`: YAML settings
- `data/`: data (gitignored)
- `docs/`: documentation
- `prompts/`: versioned prompt library
- `references/`: dictionaries and source catalogs
- `scripts/`: entry points and dated one-offs
- `src/`: importable code
- `tests/`: pytest suite

Layout standard: `../standards/claude-context-layers.md` (ccds v2 with context overrides).
