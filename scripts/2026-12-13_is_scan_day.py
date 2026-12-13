"""
Decide whether today is the monthly scan day.

Date:     2026-12-13
Purpose:  The vacation scan runs once a month, on the Friday nearest the last day of the
          month. The scheduled task fires every Friday morning and runs this first; it
          stops unless this prints "scan".
Rule:     A Friday is the scan day when it is within 3 days of some month's last day.
          Every 7-day span holds exactly one Friday, so each month gets exactly one scan day.
          It can fall in the next month: when the 31st is a Tuesday, the scan is on the 3rd.
Inputs:   optional date (YYYY-MM-DD); defaults to today's local date
Outputs:  prints "scan <month>" or "skip"; exit code 0 for scan, 1 for skip
Run:      python scripts/2026-12-13_is_scan_day.py
          python scripts/2026-12-13_is_scan_day.py 2027-01-01
"""

from __future__ import annotations

import argparse
import calendar
import datetime as dt
import sys

FRIDAY = 4  # date.weekday(): Monday is 0


def month_end(year: int, month: int) -> dt.date:
    return dt.date(year, month, calendar.monthrange(year, month)[1])


def scan_month(day: dt.date) -> str | None:
    """The month (YYYY-MM) whose scan falls on `day`, or None if `day` is not a scan day."""
    if day.weekday() != FRIDAY:
        return None
    # The nearest month end is either this month's or the previous month's.
    previous = day.replace(day=1) - dt.timedelta(days=1)
    for end in (month_end(day.year, day.month), previous):
        if abs((day - end).days) <= 3:
            return f"{end.year:04d}-{end.month:02d}"
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Is this the monthly vacation scan day?")
    parser.add_argument("date", nargs="?", help="YYYY-MM-DD (default: today)")
    args = parser.parse_args(argv)
    day = dt.date.fromisoformat(args.date) if args.date else dt.date.today()
    month = scan_month(day)
    print(f"scan {month}" if month else "skip")
    return 0 if month else 1


if __name__ == "__main__":
    sys.exit(main())
