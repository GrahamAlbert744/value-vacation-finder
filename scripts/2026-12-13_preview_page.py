"""
Preview the Artifact page for a raw scan file without changing any data.

Date:     2026-12-13
Purpose:  Check a template change (or a run still in progress) in the browser. Scores the
          rows in memory against data/history.csv (read only) and renders the page to the
          path you give. It never writes data/history.csv, data/runs/ or data/site/.
Inputs:   data/runs/<date>_raw.json (may be a partial file from a running scan)
          data/history.csv, templates/vacation_list.html, config/targets.yaml
Outputs:  the HTML file named by --out (default data/preview/index.html, git-ignored)
Run:      python scripts/2026-12-13_preview_page.py data/runs/2026-12-13b_raw.json
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCORER = ROOT / "scripts" / "2026-12-09_score_weekly_scan.py"


def load_scorer():
    spec = importlib.util.spec_from_file_location("score_weekly_scan", SCORER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    parser = argparse.ArgumentParser(description="Render a preview page from a raw scan file.")
    parser.add_argument("raw_json", help="data/runs/<date>_raw.json")
    parser.add_argument("--out", default=str(ROOT / "data" / "preview" / "index.html"))
    args = parser.parse_args()

    sws = load_scorer()
    rows = json.loads(Path(args.raw_json).read_text(encoding="utf-8"))
    history = sws.load_history()
    ranked = sws.score(rows, history)

    out = Path(args.out).resolve()
    sws.SITE = out  # build_page writes to SITE; point it at the preview path
    sws.build_page(ranked, history)
    print(f"{len(ranked)} rows -> {out}")


if __name__ == "__main__":
    main()
