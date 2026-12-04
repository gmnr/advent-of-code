#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Shared constants and calendar rules for the advent-of-code scripts
"""

__author__ = "gmnr"
__license__ = "GPL"


import re
import argparse
from datetime import datetime, timedelta, timezone
from pathlib import Path

# path constants
UTILS = Path(__file__).resolve().parent
ROOT = UTILS.parent
CACHE = UTILS / ".aoc_solutions.json"
COOKIE = UTILS / ".cookie"

# requests constants
BASE_URL = "https://adventofcode.com"
DELAY = 3
TIMEOUT = 15
USER_AGENT = "gmnr aoc solutions cache (https://github.com/gmnr)"

# problem constants
FIRST_YEAR = 2015
AOC_TZ = timezone(timedelta(hours=-5))

# regex constants
ANSWER_RE = re.compile(r"Your puzzle answer was\s*<code>(.*?)</code>", re.S)
COMPLETE_RE = re.compile(r"Both parts of this puzzle are complete", re.I)
LOGGED_OUT_RE = re.compile(r"please identify yourself", re.I)


# calendar rules
def aoc_now():
    """The current time in the AoC timezone (puzzles unlock at midnight EST)."""
    return datetime.now(AOC_TZ)


def latest_year(now):
    """The most recent AoC event (in January, that's last December's)."""
    return now.year if now.month == 12 else now.year - 1


def days_in_year(year):
    """Puzzles in an event: 25 until 2024, 12 from 2025."""
    return 25 if year <= 2024 else 12


def unlocked_days(year, now):
    """How many puzzles of `year` are available at `now`."""
    total = days_in_year(year)
    if year < now.year:
        return total
    if year > now.year or now.month < 12:
        return 0
    return min(now.day, total)


def puzzle_url(year, day):
    """The puzzle page for `year`/`day`."""
    return f"{BASE_URL}/{year}/day/{day}"


# command line
def parse_args(description, verb="check", default="all"):
    """The shared command line: `[years ...] [-c] [-d DAY]`.

    `description` is the text shown by --help (pass the script's __doc__),
    `verb` fills in the help of each argument ("years to <verb>"), and
    `default` says what happens when no year is given.
    """
    p = argparse.ArgumentParser(description=description)
    p.add_argument(
        "years", nargs="*", type=int, help=f"years to {verb} (default: {default})"
    )
    p.add_argument(
        "-c", "--current", action="store_true", help=f"only {verb} the current AoC year"
    )
    p.add_argument("-d", "--day", type=int, help=f"only {verb} this day")
    args = p.parse_args()
    if args.day is not None and not 1 <= args.day <= 25:
        p.error("--day must be between 1 and 25")
    if any(y < FIRST_YEAR or y > latest_year(aoc_now()) for y in args.years):
        p.error(f"Years must be {FIRST_YEAR} or later... and not in the Future!")
    return args


def selected_problems(args, now):
    """The unlocked (year, day) pairs picked by the command line `args`."""
    if args.current:
        years = [latest_year(now)]
    elif args.years:
        years = args.years
    else:
        years = range(FIRST_YEAR, latest_year(now) + 1)
    return [
        (y, d)
        for y in years
        for d in range(1, unlocked_days(y, now) + 1)
        if args.day in (None, d)
    ]
