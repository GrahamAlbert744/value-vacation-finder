#!/usr/bin/env bash
# Purpose: move the Phase 1-7 manual pipeline into archive/ now that the weekly connector
#          scan (prompts/weekly_scan.md) is the core of the project. Moves only; deletes nothing
#          except the folder CONTEXT.md files generated earlier today, which are regenerated
#          afterwards by ../scripts/2026-12-09_add_context_files.py so their contents lists are true.
# Date:    2026-12-09
# Inputs:  the repo tree. Outputs: archive/{docs,prompts,scripts,tests,config,references,data}/
# Run:     bash scripts/2026-12-09_archive_phase7_pipeline.sh   (from the repo root)
set -euo pipefail
cd "$(dirname "$0")/.."

mv_any () {  # git mv for tracked paths, plain mv for untracked ones
  local src="$1" dest="$2"
  mkdir -p "$dest"
  if git ls-files --error-unmatch "$src" >/dev/null 2>&1; then git mv "$src" "$dest/"; else mv "$src" "$dest/"; fi
}

# docs: everything except the folder's own CLAUDE.md / CONTEXT.md
for f in docs/*.md; do case "$(basename "$f")" in CLAUDE.md|CONTEXT.md) ;; *) mv_any "$f" archive/docs;; esac; done

# prompts: the numbered 00-15 prompts and the old indexes; keep weekly_scan.md
for f in prompts/[0-9][0-9]_*.md prompts/connector_prompts.md prompts/project_prompts.md prompts/README.md; do mv_any "$f" archive/prompts; done

# scripts: the Phase 5-7 tools
for f in build_processed_candidate_csv build_run_manifest check_processed_candidate_csv check_scoring_readiness \
         draft_component_scoring flatten_candidate_to_row validate_candidate_schema validate_scoring_config; do
  mv_any "scripts/$f.py" archive/scripts
done

# tests that exercise the archived scripts
for f in test_flatten_and_processed_csv test_scoring_block_invariant test_scoring_config test_validate_candidate_schema; do
  mv_any "tests/$f.py" archive/tests
done

# config: the old run, scoring and filtering settings and the 150-city watchlist
for f in destination_filter.yaml destinations_watchlist.yaml entry_requirements_template.yaml \
         scoring_weights.yaml search_run_template.yaml source_config.yaml search_runs; do
  mv_any "config/$f" archive/config
done

# references: the old operating policy and sample candidates
for f in project_full_instructions.md sample_candidates sample_processed; do mv_any "references/$f" archive/references; done

# data: the one Phase 6 run manifest
mv_any data/run_manifests archive/data

# Regenerate folder CONTEXT.md files for this repo (generated today, untracked)
for d in docs prompts scripts tests config references; do
  if ! git ls-files --error-unmatch "$d/CONTEXT.md" >/dev/null 2>&1; then rm -f "$d/CONTEXT.md"; fi
done
python ../scripts/2026-12-09_add_context_files.py | grep -i "value-vacation" || true

echo "Archive done:"; find archive -maxdepth 2 -type d | sort
