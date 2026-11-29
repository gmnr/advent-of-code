#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Download every missing input.txt, for all the years of advent-of-code or the given ones.

Usage: bulk_download.py [YEAR ...]
Existing inputs are kept, so it is safe to re-run. Uses the same .cookie as get_input.py.
"""

__author__ = "gmnr"
__license__ = "GPL"


import sys
import time
from datetime import date

from utilities.get_input import ROOT, InputNotAvailable, download

FIRST_YEAR = 2015
DELAY = 2  # seconds between requests: the site asks automated tools to throttle


def days_in(year):
    """Puzzles in an event: 25 until 2024, 12 from 2025."""
    return 25 if year < 2025 else 12


def released(year, today):
    """How many puzzles of `year` are out by `today`."""
    if year < today.year:
        return days_in(year)
    if year == today.year and today.month == 12:
        return min(today.day, days_in(year))
    return 0


def main():
    today = date.today()
    years = [int(y) for y in sys.argv[1:]] or range(FIRST_YEAR, today.year + 1)

    fetched = 0
    for year in years:
        for day in range(1, released(year, today) + 1):
            input_file = ROOT / str(year) / f"{day:02d}" / "input.txt"
            if input_file.exists():
                continue

            if fetched:
                time.sleep(DELAY)
            try:
                text = download(year, day)
            except InputNotAvailable as e:
                # a bad cookie fails every request: stop instead of hammering the site
                sys.exit(f"{e}\nStopped after {fetched} downloads.")

            input_file.parent.mkdir(parents=True, exist_ok=True)
            input_file.write_text(text)
            fetched += 1
            print(f"Imported input.txt @ {year}/{day:02d}")

    print(f"Done: {fetched} inputs downloaded, the others were already there.")


if __name__ == "__main__":
    main()
