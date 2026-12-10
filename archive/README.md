# archive/

The Phase 1–7 manual pipeline (June–July 2026), kept as history. It is **not used** by the
weekly scan.

That pipeline captured one destination at a time through numbered connector prompts
(Skyscanner, Expedia, Tripadvisor, Viator, travel advisories), validated each candidate
against a schema, flattened it to CSV, scored it with weighted components, and benchmarked
it against published cost guides. Only one candidate (Lisbon, Oct 2026) went all the way
through.

It was retired on 2026-12-09, when the project became a weekly connector routine
(`intent.md`, `prompts/weekly_scan.md`). The parts still in use are
`src/value_vacation_finder/benchmarking/fair_value.py` (discount and label helpers) and
`config/traveler_profile.yaml`.

| Folder | What it held |
|---|---|
| `docs/` | Phase plans, methodology, schema and scoring docs, Lisbon review notes |
| `prompts/` | Prompts `00`–`15` and their indexes |
| `scripts/` | validate → flatten → processed CSV → readiness → draft scoring; run manifests |
| `tests/` | Tests for those scripts. They don't run from here, because `pytest.ini` limits pytest to `tests/` |
| `config/` | Scoring weights, source config, filters, search-run templates, the 150-city watchlist |
| `references/` | The full operating policy, sample candidates |
| `data/` | The one run manifest (Lisbon, 2026-06-25) |
