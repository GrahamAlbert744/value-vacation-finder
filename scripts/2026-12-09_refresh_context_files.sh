#!/usr/bin/env bash
# Purpose: after the 2026-12-09 rebuild and archive, regenerate this repo's CONTEXT.md files
#          (root and folders), so their contents lists and data flow describe the new layout.
#          The hub generator never overwrites, so the stale files are removed first. Folder
#          CLAUDE.md files are regenerated too, for config/data/prompts/references/src, whose
#          rules named the retired pipeline. The generator's vacation entries were updated the same day.
# Date:    2026-12-09
# Inputs:  ../scripts/2026-12-09_add_context_files.py. Outputs: CONTEXT.md / CLAUDE.md files in this repo.
# Run:     bash scripts/2026-12-09_refresh_context_files.sh   (from the repo root)
set -euo pipefail
cd "$(dirname "$0")/.."
rm -f CONTEXT.md
for d in config data docs prompts references scripts src tests; do rm -f "$d/CONTEXT.md"; done
for d in config data prompts references src; do rm -f "$d/CLAUDE.md"; done
python ../scripts/2026-12-09_add_context_files.py
