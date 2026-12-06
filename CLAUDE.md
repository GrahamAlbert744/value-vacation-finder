# Value Vacation Finder

Screens vacations from Boston (BOS, 2 adults, 7–21 days) for value: compares the total
cost of flights + lodging + activities against comparable benchmark trips, with safety
and entry-requirement screening. Decision support only — never books travel.

**Purpose, hypotheses and status:** see the Purpose card at the top of `README.md`. The
work follows `../standards/research-lifecycle.md`.

## Orientation
- `docs/project_status.md` — current phase (Phase 7, first low-confidence benchmark pass)
- `references/project_full_instructions.md` — full operating policy
- `docs/known_limitations.md`, `docs/scoring_methodology.md`, `docs/search_run_protocol.md`
- `prompts/` — numbered connector and workflow prompts (Skyscanner, Expedia,
  Tripadvisor, Viator, travel advisories)

## Layout
- `config/` — traveler profile, watchlist, scoring weights, per-run YAML in `search_runs/`
- `data/run_manifests/` — one manifest per search run
- `scripts/` — validate → flatten → build processed CSV → readiness check → draft scoring
- `src/value_vacation_finder/` — package (only `benchmarking/fair_value.py` has real code;
  other subpackages are empty stubs)
- `tests/` — pytest

## Commands
```powershell
python -m venv .venv; .venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
python scripts/validate_candidate_schema.py
```

## Rules
- A candidate is only valid if origin, destination, dates, travelers, currency and
  search run ID all match.
- Every capture gets a search run ID and a run manifest; never silently inflate a score.
- No "undervalued" label without a real fair-value benchmark; flag low-confidence results.
- Human review before any travel decision.
