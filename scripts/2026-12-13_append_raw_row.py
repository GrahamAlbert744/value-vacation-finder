"""
Append one scan row to a run's raw JSON file.

Date:     2026-12-13 (monthly scan vvf_20261213b, started by hand via data/run_now.txt)
Purpose:  Save each place x window row as soon as it is priced, so nothing is lost if the
          conversation is compacted (prompts/monthly_scan.md step 3).
Inputs:   argv[1] = path to data/runs/<date>_raw.json (created as [] if missing)
          argv[2] = path to a JSON file holding one row object
Outputs:  the raw file with the row appended; prints the new row count
Run:      python scripts/2026-12-13_append_raw_row.py data/runs/2026-12-13b_raw.json row.json
"""
import json
import sys
from pathlib import Path

raw = Path(sys.argv[1])
row = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
rows = json.loads(raw.read_text(encoding="utf-8")) if raw.exists() else []
rows.append(row)
raw.write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")
print(len(rows), "rows")
