"""Tests for scripts/2026-12-09_score_weekly_scan.py (value logic only, no files)."""

import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "2026-12-09_score_weekly_scan.py"
spec = importlib.util.spec_from_file_location("score_weekly_scan", SCRIPT)
sws = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sws)


def row(place, region, total_flight, lodging, nights=7, needs_air=True, run="vvf_new", status="ok"):
    return {"run_id": run, "run_date": "2027-01-03", "place": place, "tier": "primary", "region": region,
            "needs_airfare": needs_air, "depart_date": "2027-04-02", "return_date": "2027-04-09",
            "nights": nights, "status": status, "flight_usd": total_flight, "lodging_total_usd": lodging}


def hist(place, total, run):
    return {"run_id": run, "place": place, "nights": "7", "total_usd": str(total)}


def test_lodging_only_trip_totals_without_flight():
    out = sws.score([row("Quebec City", "Quebec", None, 700.0, nights=3, needs_air=False)], [])
    assert out[0]["total_usd"] == 700.0
    assert out[0]["value_label"] == "no_history_yet_low_confidence"


def test_missing_flight_is_incomplete_not_zero():
    out = sws.score([row("Lisbon", "Western Europe", None, 600.0)], [])
    assert out[0]["total_usd"] is None
    assert out[0]["status"] == "incomplete"


def test_history_comparison_needs_three_runs_and_ranks_first():
    history = [hist("Lisbon", t, f"vvf_{i}") for i, t in enumerate([3000, 3100, 2900])]
    rows = [row("Lisbon", "Western Europe", 1600.0, 800.0),   # 2400 vs usual 3000 -> 20% below
            row("Paris", "Western Europe", 1500.0, 1500.0),
            row("Rome", "Western Europe", 1400.0, 1300.0)]
    out = sws.score(rows, history)
    lisbon = next(r for r in out if r["place"] == "Lisbon")
    assert lisbon["n_prior_runs"] == 3
    assert lisbon["vs_usual_pct"] == 0.2
    assert lisbon["value_label"] == "directionally_undervalued_medium_confidence"
    assert lisbon["rank"] == 1


def test_basic_fare_adds_its_bag_fee():
    r = row("Halifax", "Atlantic Canada", 1713.72, 800.0, nights=5)
    r.update(fare_basic=True, bag_fee_usd=360.0)
    out = sws.score([r], [])
    assert out[0]["total_usd"] == round(1713.72 + 360.0 + 800.0, 2)


def test_basic_fare_without_bag_fee_is_not_priced():
    r = row("Halifax", "Atlantic Canada", 1713.72, 800.0, nights=5)
    r["fare_basic"] = True
    out = sws.score([r], [])
    assert out[0]["total_usd"] is None
    assert out[0]["status"] == "incomplete"


def test_peers_are_grouped_by_trip_type_not_region():
    ski = row("Oslo", "Scandinavia", 1000.0, 400.0, nights=10)
    ski2 = row("Åre", "Scandinavia", 1000.0, 1000.0, nights=10)
    other = row("Oberstdorf", "Germany", 1000.0, 2000.0, nights=10)
    for r in (ski, ski2, other):
        r["trip_type"] = "active_ski"
    out = sws.score([ski, ski2, other], [])
    # All three are one peer group, so the lone German row still gets a comparison.
    assert next(r for r in out if r["place"] == "Oberstdorf")["vs_peers_pct"] is not None


def test_history_ignores_runs_for_a_different_party():
    history = [hist("Punta Cana", t, f"vvf_{i}") for i, t in enumerate([2000, 2100, 1900])]  # 2 adults
    r = row("Punta Cana", "Caribbean", 3000.0, 3000.0)
    r["party"] = "4 adults, 2 rooms"
    out = sws.score([r], history)
    assert out[0]["n_prior_runs"] == 0
    assert out[0]["value_label"] == "no_history_yet_low_confidence"


def test_peer_comparison_counts_half():
    rows = [row("A", "Southeast Asia", 1000.0, 400.0, nights=10),
            row("B", "Southeast Asia", 1000.0, 1000.0, nights=10)]
    out = sws.score(rows, [])
    a = next(r for r in out if r["place"] == "A")
    assert a["vs_peers_pct"] is not None and a["vs_peers_pct"] > 0
    assert a["value_score"] == round(a["vs_peers_pct"] * 0.5, 4)
