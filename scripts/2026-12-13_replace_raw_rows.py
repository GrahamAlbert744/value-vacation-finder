"""
Replace rows in a run's raw JSON file with re-priced versions.

Date:     2026-12-13 (Decision 002: Atlantic Canada basic fares re-priced with their bag fee)
Purpose:  A row that was searched again in the same run (same run ID) replaces the old row
          for the same place and depart date, so the run is not double-counted when re-scored.
Inputs:   raw     = path to data/runs/<date>_raw.json
          updates = path to a JSON file holding a list of field updates; each must name
                    "place" and "depart_date", and only the fields given are changed
Outputs:  the raw file, rewritten; prints each replaced row. Fails, writing nothing, if an
          update matches no row or more than one, so nothing is silently added or lost.
Run:      python scripts/2026-12-13_replace_raw_rows.py data/runs/2026-12-13b_raw.json updates.json
"""
import argparse
import json
import sys
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("raw", type=Path)
    parser.add_argument("updates", type=Path)
    args = parser.parse_args()

    rows = json.loads(args.raw.read_text(encoding="utf-8"))
    updates = json.loads(args.updates.read_text(encoding="utf-8"))

    for upd in updates:
        hits = [r for r in rows
                if r["place"] == upd["place"] and r["depart_date"] == upd["depart_date"]]
        if len(hits) != 1:
            sys.exit(f"{upd['place']} {upd['depart_date']}: {len(hits)} matching rows, expected 1")
        hits[0].update(upd)
        print("replaced", upd["place"], upd["depart_date"], "->", hits[0].get("status"))

    args.raw.write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")
    print(len(rows), "rows")


if __name__ == "__main__":
    main()
