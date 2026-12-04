#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Fetch and build a cache of correct answers
"""

__author__ = "gmnr"
__license__ = "GPL"


import re
import json
import html
import requests
import time
import argparse
from datetime import datetime, timezone, timedelta
from pathlib import Path

# requests contsants
DELAY = 3
TIMEOUT = 15

# path constants
UTILS = Path(__file__).resolve().parent
CACHE = UTILS / ".aoc_solutions.json"
COOKIE = UTILS / ".cookie"

# problem constants
YEARS = range(2015, datetime.now().year + 1)
AOC_TZ = timezone(timedelta(hours=-5))

# regex constants
ANSWER_RE = re.compile(r"Your puzzle answer was\s*<code>(.*?)</code>", re.S)
COMPLETE_RE = re.compile(r"Both parts of this puzzle are complete", re.I)


def parse_args():
    """Parse arguments"""
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("years", nargs="*", type=int, help="years to update (default: all)")
    p.add_argument(
        "-c", "--current", action="store_true", help="only update the current AoC year"
    )
    p.add_argument("-d", "--day", type=int, help="only update this day")
    return p.parse_args()


def days_in_year(year):
    """How many problems are in a given year?"""
    return 25 if year <= 2024 else 12


def unlocked_days(year: int) -> int:
    """How many puzzles of `year` are available"""
    now = datetime.now(AOC_TZ)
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
            print(f"Warning: {path} is corrupt, starting a new cache.")
    return {}


def save_cache(path, cache):
    """Save cache"""
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(cache, indent=2, sort_keys=True))
    tmp.replace(path)


def download(year, day):
    """The input text for `year`/`day`, or InputNotAvailable with the reason."""
    if not COOKIE.exists():
        raise ValueError(
            f"Missing {COOKIE}: put your adventofcode.com session cookie there"
        )

    url = f"https://adventofcode.com/{year}/day/{day}"
    try:
        r = requests.get(
            url, cookies={"session": COOKIE.read_text().strip()}, timeout=TIMEOUT
        )
    except requests.RequestException as e:
        raise ValueError(f"Could not reach adventofcode.com: {e}") from e

    if r.status_code != 200:
        reason = " ".join(r.text.split())[:120]
        raise ValueError(
            f"Page for {year}/{day:02d} not available ({r.status_code}): {reason}"
        )
    return r.text


def parse_page(page):
    """Return solutions for page"""
    answers = [html.unescape(a.strip()) for a in ANSWER_RE.findall(page)]
    entry = {}
    if len(answers) >= 1:
        entry["part1"] = answers[0]
    if len(answers) >= 2:
        entry["part2"] = answers[1]
    entry["complete"] = bool(COMPLETE_RE.search(page))
    return entry


def main():
    args = parse_args()
    if args.current:
        years = [datetime.now(AOC_TZ).year]
    elif args.years:
        years = args.years
    else:
        years = YEARS

    cache = load_cache(CACHE)
    problems = [
        (y, d)
        for y in years
        for d in range(1, unlocked_days(y) + 1)
        if (args.day is None or d == args.day)
        and not cache.get(str(y), {}).get(format(d, "02d"), {}).get("complete")
    ]

    print(f"  Year/Day         Part 1     |     Part 2     |")
    new_answers = 0
    for _, (y, d) in enumerate(problems):
        if _:
            time.sleep(DELAY)
        page = download(y, d)
        entry = parse_page(page)
        old = cache.get(str(y), {}).get(format(d, "02d"), {})
        if entry != old:
            new_answers += 1
        if entry.get("part1"):
            cache.setdefault(str(y), {})[format(d, "02d")] = entry
            stars = "★★" if entry["complete"] else "★"
            p1 = str(entry.get("part1"))
            p2 = str(entry.get("part2", "-"))
            print(f"  {y}/{d:02d}: {stars:^2}  {p1:^15}| {p2:^15}|")
        else:
            cache.setdefault(str(y), {})[format(d, "02d")] = entry
            stars = "  "
            p1 = "-"
            p2 = "-"
            print(f"  {y}/{d:02d}: {stars:^2}  {p1:^15}| {p2:^15}|")
        save_cache(CACHE, cache)

    print(f"\nDone. {new_answers} day(s) updated -> {CACHE}")


if __name__ == "__main__":
    main()
