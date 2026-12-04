#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Download every missing input.txt, for all the years of advent-of-code or the given ones.
"""

__author__ = "gmnr"
__license__ = "GPL"


import sys
import time

from utilities.get_input import InputNotAvailable, download
from utilities.helper import (
    DELAY,
    FIRST_YEAR,
    ROOT,
    aoc_now,
    latest_year,
    unlocked_days,
)


def main():
    now = aoc_now()
    years = [int(y) for y in sys.argv[1:]] or range(FIRST_YEAR, latest_year(now) + 1)

    fetched = 0
    for year in years:
        for day in range(1, unlocked_days(year, now) + 1):
            input_file = ROOT / str(year) / f"{day:02d}" / "input.txt"
            if input_file.exists():
                continue

            if fetched:
                time.sleep(DELAY)
            try:
                text = download(year, day)
            except InputNotAvailable as e:
                sys.exit(f"{e}\nStopped after {fetched} downloads.")

            input_file.parent.mkdir(parents=True, exist_ok=True)
            input_file.write_text(text)
            fetched += 1
            print(f"Imported input.txt @ {year}/{day:02d}")

    print(f"Done: {fetched} inputs downloaded, the others were already there.")


if __name__ == "__main__":
    main()
