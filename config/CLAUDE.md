# config/: rules

Rules for files in this folder. The repo's root `CLAUDE.md` still applies; see `CONTEXT.md` here for what the folder holds.

- Thresholds and weights live here, not in code; code reads them through the one config module.
- No secrets here; use `.env` (gitignored) and environment variables.
- A change that alters results gets a decision-log entry explaining why.
- `search_runs/` holds one YAML per search run.
