"""Tests for scripts/2026-12-13_is_scan_day.py (Friday nearest the end of the month)."""

import datetime as dt
import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "2026-12-13_is_scan_day.py"
spec = importlib.util.spec_from_file_location("is_scan_day", SCRIPT)
isd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(isd)

D = dt.date.fromisoformat


def test_friday_after_month_end_counts_for_previous_month():
    # Dec 31 2026 is a Thursday; the nearest Friday is Jan 1 2027.
    assert isd.scan_month(D("2027-01-01")) == "2026-12"


def test_friday_before_month_end():
    # Jan 31 2027 is a Sunday; the nearest Friday is Jan 29.
    assert isd.scan_month(D("2027-01-29")) == "2027-01"


def test_other_fridays_and_weekdays_skip():
    assert isd.scan_month(D("2027-01-22")) is None   # Friday, 9 days before month end
    assert isd.scan_month(D("2027-01-28")) is None   # Thursday


def test_exactly_one_scan_day_per_month_over_three_years():
    day, months = D("2027-01-01"), []
    while day < D("2030-01-01"):
        month = isd.scan_month(day)
        if month:
            months.append(month)
        day += dt.timedelta(days=1)
    # The window also catches Dec 2026's scan (Jan 1 2027); every month must appear once.
    assert len(months) == len(set(months))
    expected = {f"{y}-{m:02d}" for y in (2027, 2028, 2029) for m in range(1, 13)}
    assert expected <= set(months)
