#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Fetch and build a cache of correct answers
"""

__author__ = "gmnr"
__license__ = "GPL"


import re
import sys
import time
import argparse
import html
import json
import requests
from datetime import datetime, timedelta, timezone
from pathlib import Path

# requests constants
DELAY = 3
TIMEOUT = 15
USER_AGENT = "gmnr aoc solutions cache (https://github.com/gmnr)"

# path constants
UTILS = Path(__file__).resolve().parent
CACHE = UTILS / ".aoc_solutions.json"
COOKIE = UTILS / ".cookie"

# problem constants
FIRST_YEAR = 2015
AOC_TZ = timezone(timedelta(hours=-5))

# regex constants
ANSWER_RE = re.compile(r"Your puzzle answer was\s*<code>(.*?)</code>", re.S)
COMPLETE_RE = re.compile(r"Both parts of this puzzle are complete", re.I)
LOGGED_OUT_RE = re.compile(r"please identify yourself", re.I)


class FetchError(Exception):
    """A single page could not be fetched: skip it and go on."""


class SessionExpired(Exception):
    """The cookie is missing or no longer valid: stop everything."""


def parse_args():
    """Parse arguments"""
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("years", nargs="*", type=int, help="years to update (default: all)")
    p.add_argument(
        "-c", "--current", action="store_true", help="only update the current AoC year"
    )
    p.add_argument("-d", "--day", type=int, help="only update this day")
    args = p.parse_args()
    if args.day is not None and not 1 <= args.day <= 25:
        p.error("--day must be between 1 and 25")
    if any(y < FIRST_YEAR for y in args.years):
        p.error(f"years must be {FIRST_YEAR} or later")
    return args


def latest_year(now):
    """The most recent AoC event (in January, that's last December's)."""
    return now.year if now.month == 12 else now.year - 1


def days_in_year(year):
    """How many problems are in a given year?"""
    return 25 if year <= 2024 else 12


def unlocked_days(year, now):
    """How many puzzles of `year` are available"""
    total = days_in_year(year)
    if year < now.year:
        return total
    if year > now.year or now.month < 12:
        return 0
    return min(now.day, total)


def load_cache(path):
    """Try loading the file"""
    if path.is_file():
        try:
            return json.loads(path.read_text())
        except json.JSONDecodeError:
            print(f"Warning: {path} is corrupt, starting a new cache.", file=sys.stderr)
    return {}


def save_cache(path, cache):
    """Save cache"""
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(cache, indent=2, sort_keys=True))
    tmp.replace(path)


def make_session():
    """One HTTP session (keep-alive, cookie and headers set once)."""
    if not COOKIE.is_file():
        raise SessionExpired(
            f"Missing {COOKIE}: put your adventofcode.com session cookie there"
        )
    s = requests.Session()
    s.cookies.set("session", COOKIE.read_text().strip())
    s.headers["User-Agent"] = USER_AGENT
    return s


def fetch_page(session, year, day):
    """The HTML of the puzzle page for `year`/`day`."""
    url = f"https://adventofcode.com/{year}/day/{day}"
    try:
        r = session.get(url, timeout=TIMEOUT)
    except requests.RequestException as e:
        raise FetchError(f"could not reach adventofcode.com: {e}") from e

    if r.status_code == 400:
        raise SessionExpired("Bad request: the session cookie is invalid")
    if r.status_code != 200:
        reason = " ".join(r.text.split())[:120]
        raise FetchError(f"not available ({r.status_code}): {reason}")
    if LOGGED_OUT_RE.search(r.text):
        raise SessionExpired("Not logged in: the session cookie has expired")
    return r.text


def parse_page(page):
    """Return solutions for page"""
    answers = [html.unescape(a.strip()) for a in ANSWER_RE.findall(page)]
    entry = dict(zip(("part1", "part2"), answers))
    entry["complete"] = bool(COMPLETE_RE.search(page))
    return entry


def summary(entry):
    """What matters in an entry, for change detection."""
    return entry.get("part1"), entry.get("part2"), bool(entry.get("complete"))


def print_row(year, day, entry):
    stars = "★★" if entry.get("complete") else "★" if entry.get("part1") else ""
    p1 = entry.get("part1", "-")
    p2 = entry.get("part2", "-")
    print(f"  {year}/{day:02d}: {stars:^2}  {p1:^15}| {p2:^15}|")


def main():
    args = parse_args()
    now = datetime.now(AOC_TZ)
    if args.current:
        years = [latest_year(now)]
    elif args.years:
        years = args.years
    else:
        years = range(FIRST_YEAR, latest_year(now) + 1)

    cache = load_cache(CACHE)
    problems = [
        (y, d)
        for y in years
        for d in range(1, unlocked_days(y, now) + 1)
        if args.day in (None, d)
        and not cache.get(str(y), {}).get(f"{d:02d}", {}).get("complete")
    ]
    if not problems:
        print("Nothing to update.")
        return 0

    try:
        session = make_session()
    except SessionExpired as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    print("  Year/Day         Part 1     |     Part 2     |")
    updated = failed = 0
    try:
        for i, (y, d) in enumerate(problems):
            if i:
                time.sleep(DELAY)
            try:
                page = fetch_page(session, y, d)
            except FetchError as e:
                print(f"  {y}/{d:02d}: {e}", file=sys.stderr)
                failed += 1
                continue

            year_cache = cache.setdefault(str(y), {})
            old = year_cache.get(f"{d:02d}", {})
            new = {**old, **parse_page(page)}
            print_row(y, d, new)
            if summary(new) != summary(old):
                year_cache[f"{d:02d}"] = new
                save_cache(CACHE, cache)
                updated += 1
    except SessionExpired as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nInterrupted.", file=sys.stderr)
        return 130
    finally:
        print(f"\nDone. {updated} day(s) updated, {failed} failed -> {CACHE}")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
