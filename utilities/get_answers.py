#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Fetch and build a cache of correct answers
"""

__author__ = "gmnr"
__license__ = "GPL"


import sys
import time
import html
import json
import requests

from utilities.helper import (
    ANSWER_RE,
    CACHE,
    COMPLETE_RE,
    COOKIE,
    DELAY,
    LOGGED_OUT_RE,
    TIMEOUT,
    USER_AGENT,
    aoc_now,
    parse_args,
    puzzle_url,
    selected_problems,
)


class FetchError(Exception):
    """A single page could not be fetched: skip it and go on."""


class SessionExpired(Exception):
    """The cookie is missing or no longer valid: stop everything."""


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
    url = puzzle_url(year, day)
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
    args = parse_args(__doc__, verb="update")
    cache = load_cache(CACHE)
    problems = [
        (y, d)
        for y, d in selected_problems(args, aoc_now())
        if not cache.get(str(y), {}).get(f"{d:02d}", {}).get("complete")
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
