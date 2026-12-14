"""
Score one weekly vacation scan and build the "Vacation value list" page.

Date:     2026-12-09 (written for the connector-driven weekly routine)
Purpose:  Turn the raw connector rows Claude saved for one run into totals, value
          comparisons and a ranked list; append them to the price history; render the
          Artifact page from templates/vacation_list.html.
Inputs:   data/runs/<YYYY-MM-DD>_raw.json  (list of rows; schema in prompts/weekly_scan.md)
          data/history.csv                 (all earlier scored rows; created if missing)
Outputs:  data/runs/<YYYY-MM-DD>.csv       (this run, scored and ranked)
          data/history.csv                 (this run appended; re-running a run ID replaces it)
          data/site/index.html             (the page to publish)
Run:      python scripts/2026-12-09_score_weekly_scan.py data/runs/2026-12-13_raw.json
Changed:  2026-12-13: rows carry `trip_type` and `party` (Anjali's trip types; runs are now
          monthly). Peers are grouped by trip type, history is matched on party too, and the
          page gets one section per trip type (labels from config/targets.yaml).

Value logic (never invents a price):
  total_usd        = flight_usd (0 if no airfare needed) + bag_fee_usd (basic fares, from 2026-12-13)
                     + lodging_total_usd (+ activities_usd if given). A row with fare_basic true
                     and no bag_fee_usd is "incomplete", never priced without its bags.
  vs_peers_pct     = how far this trip's cost per night sits below the median cost per night of
                     the same trip type in this run (rows without a trip type: same region and
                     tier) (cross-sectional; usable from the first run)
  vs_usual_pct     = how far the total sits below the median of earlier runs for the same place,
                     trip length and party (time series; needs >= 3 earlier runs, else "no history yet")
  value_score      = vs_usual_pct when history exists, otherwise vs_peers_pct * 0.5
                     (peer comparisons are weaker evidence, so they count half)
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from value_vacation_finder.benchmarking.fair_value import (  # noqa: E402
    calculate_discount_pct,
    classify_undervalued_flag,
)

HISTORY = ROOT / "data" / "history.csv"
TEMPLATE = ROOT / "templates" / "vacation_list.html"
SITE = ROOT / "data" / "site" / "index.html"
TARGETS = ROOT / "config" / "targets.yaml"
DEFAULT_PARTY = "2 adults"  # rows written before 2026-12-13 have no party column

FIELDS = [
    "run_id", "run_date", "place", "trip_type", "party", "tier", "region",
    "depart_date", "return_date", "nights",
    "status", "flight_usd", "fare_basic", "bag_fee_usd", "flight_summary", "flight_link",
    "lodging_name", "lodging_rating",
    "lodging_total_usd", "lodging_source", "lodging_link", "activities_usd", "notes",
    "total_usd", "per_night_usd", "vs_peers_pct", "n_prior_runs", "usual_total_usd",
    "vs_usual_pct", "value_label", "value_score", "rank",
]


def num(value):
    """Float or None; never turns a missing price into 0."""
    if value in (None, ""):
        return None
    return float(value)


def load_history() -> list[dict]:
    if not HISTORY.exists():
        return []
    with HISTORY.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def party_of(row: dict) -> str:
    """Who the price covers, e.g. '2 adults' or '4 adults, 2 rooms'."""
    return row.get("party") or DEFAULT_PARTY


def peer_key(row: dict) -> tuple:
    """Rows of one trip type are compared with each other; older rows fall back to region + tier."""
    if row.get("trip_type"):
        return ("trip_type", row["trip_type"])
    return (row.get("region"), row.get("tier"))


def load_trip_types() -> list[dict]:
    """Trip types in config order, as [{key, label, every_run}] for the page."""
    import yaml  # local import: the scoring logic and tests don't need PyYAML

    cfg = yaml.safe_load(TARGETS.read_text(encoding="utf-8"))
    return [{"key": k, "label": v.get("label", k), "every_run": bool(v.get("every_run"))}
            for k, v in (cfg.get("trip_types") or {}).items()]


def score(rows: list[dict], history: list[dict]) -> list[dict]:
    run_ids = {r["run_id"] for r in rows}
    prior = [h for h in history if h["run_id"] not in run_ids and h.get("total_usd")]

    for r in rows:
        r["nights"] = int(r["nights"])
        flight = num(r.get("flight_usd"))
        lodging = num(r.get("lodging_total_usd"))
        activities = num(r.get("activities_usd")) or 0.0
        bags = num(r.get("bag_fee_usd"))
        needs_air = r.get("needs_airfare", True) not in (False, "false", "False")
        basic = r.get("fare_basic") in (True, "true", "True")
        # A basic fare is priced only with its bag fee; without one it would look too cheap.
        bags_ok = not basic or bags is not None
        if (r.get("status", "ok") == "ok" and lodging is not None and bags_ok
                and (flight is not None or not needs_air)):
            r["total_usd"] = round((flight or 0.0) + (bags or 0.0) + lodging + activities, 2)
            r["per_night_usd"] = round(r["total_usd"] / r["nights"], 2)
        else:
            r["total_usd"] = None
            r["per_night_usd"] = None
            if r.get("status", "ok") == "ok":
                r["status"] = "incomplete"

    # Cross-sectional: compare cost per night with peers of the same trip type this run.
    groups: dict[tuple, list[float]] = {}
    for r in rows:
        if r["per_night_usd"] is not None:
            groups.setdefault(peer_key(r), []).append(r["per_night_usd"])
    for r in rows:
        peers = groups.get(peer_key(r), [])
        if r["per_night_usd"] is not None and len(peers) >= 2:
            r["vs_peers_pct"] = calculate_discount_pct(statistics.median(peers), r["per_night_usd"])
        else:
            r["vs_peers_pct"] = None

    # Time series: compare with earlier runs for the same place, trip length and party.
    for r in rows:
        past = [float(h["total_usd"]) for h in prior
                if h["place"] == r["place"] and int(h["nights"]) == r["nights"]
                and party_of(h) == party_of(r)][-12:]
        r["n_prior_runs"] = len(past)
        r["usual_total_usd"] = round(statistics.median(past), 2) if past else None
        if r["total_usd"] is None:
            r["vs_usual_pct"], r["value_label"] = None, r["status"]
        elif len(past) >= 3:
            confidence = "high" if len(past) >= 8 else "medium"
            r["vs_usual_pct"] = calculate_discount_pct(r["usual_total_usd"], r["total_usd"])
            r["value_label"] = classify_undervalued_flag(r["vs_usual_pct"], confidence)
        else:
            r["vs_usual_pct"], r["value_label"] = None, "no_history_yet_low_confidence"

        if r["vs_usual_pct"] is not None:
            r["value_score"] = r["vs_usual_pct"]
        elif r["vs_peers_pct"] is not None:
            r["value_score"] = round(r["vs_peers_pct"] * 0.5, 4)
        else:
            r["value_score"] = None

    ranked = sorted(rows, key=lambda r: (r["value_score"] is None, -(r["value_score"] or 0)))
    for i, r in enumerate(ranked, 1):
        r["rank"] = i if r["value_score"] is not None else None
    return ranked


def write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: ("" if r.get(k) is None else r.get(k)) for k in FIELDS})


def build_page(ranked: list[dict], history: list[dict]) -> None:
    this_run = ranked[0]["run_id"]
    archive: dict[str, list[dict]] = {}
    for h in history:
        if h["run_id"] != this_run and h.get("rank"):
            archive.setdefault(h["run_date"], []).append(h)
    past_weeks = [
        {"run_date": d, "top": sorted(v, key=lambda h: int(h["rank"]))[:3]}
        for d, v in sorted(archive.items(), reverse=True)
    ]
    data = {"run_id": this_run, "run_date": ranked[0]["run_date"], "rows": ranked,
            "archive": past_weeks, "trip_types": load_trip_types()}
    blob = json.dumps(data, default=str).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8").replace("/*__DATA__*/null", blob)
    SITE.parent.mkdir(parents=True, exist_ok=True)
    SITE.write_text(html, encoding="utf-8")


def main(raw_path: str) -> None:
    raw = Path(raw_path).resolve()
    rows = json.loads(raw.read_text(encoding="utf-8"))
    if not rows:
        sys.exit("No rows in " + raw_path)
    history = load_history()
    ranked = score(rows, history)

    out_csv = raw.with_name(raw.name.replace("_raw.json", ".csv"))
    write_csv(out_csv, ranked)

    run_ids = {r["run_id"] for r in ranked}
    kept = [h for h in history if h["run_id"] not in run_ids]
    write_csv(HISTORY, kept + [{k: ("" if r.get(k) is None else r.get(k)) for k in FIELDS} for r in ranked])
    build_page(ranked, load_history())

    ok = sum(1 for r in ranked if r["total_usd"] is not None)
    print(f"{len(ranked)} rows ({ok} priced) -> {out_csv.relative_to(ROOT)}, history, {SITE.relative_to(ROOT)}")
    for r in ranked[:5]:
        if r["total_usd"] is not None:
            print(f"  #{r['rank']} {r['place']} {r['depart_date']} {r['nights']}n ${r['total_usd']:,.0f} {r['value_label']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Score one weekly vacation scan and build the page.")
    parser.add_argument("raw_json", help="data/runs/<YYYY-MM-DD>_raw.json")
    main(parser.parse_args().raw_json)
