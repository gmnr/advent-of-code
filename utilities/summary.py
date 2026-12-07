#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Run the solutions, check them against the cached answers and time each one
"""

__author__ = "gmnr"
__license__ = "GPL"


import sys
import time
import subprocess

from utilities.get_answers import load_cache
from utilities.helper import (
    CACHE,
    ROOT,
    aoc_now,
    parse_args,
    selected_problems,
)

PARTS = ("part1", "part2")
MARK = {True: "★", False: "✘", None: "·"}
RUN_TIMEOUT = 15


def run_solution(script):
    """Run script"""
    start = time.perf_counter()
    try:
        r = subprocess.run(
            [sys.executable, script.name],
            cwd=script.parent,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=RUN_TIMEOUT,
        )
    except subprocess.TimeoutExpired:
        return "TIMEOUT", "", time.perf_counter() - start
    elapsed = time.perf_counter() - start
    if r.returncode != 0:
        last = (r.stderr.strip().splitlines() or ["?"])[-1]
        return f"ERROR {last[:60]}", r.stdout, elapsed
    return None, r.stdout, elapsed


def check(stdout, entry):
    """For each part: True/False if its answer is printed, None if none cached."""
    lines = {line.strip() for line in stdout.splitlines()}
    return [entry[p] in lines if p in entry else None for p in PARTS]


def main():
    args = parse_args(__doc__, verb="check")
    problems = selected_problems(args, aoc_now())
    cache = load_cache(CACHE)

    print("  Year/Day  P1 P2     Time   Status")
    tally = {}
    times = []
    try:
        for year, day in problems:
            script = ROOT / str(year) / f"{day:02d}" / f"day{day:02d}.py"
            entry = cache.get(str(year), {}).get(f"{day:02d}", {})
            marks = [None, None]
            elapsed = None

            if not script.is_file():
                status = "MISSING"
            else:
                status, stdout, elapsed = run_solution(script)
                if status is None:
                    marks = check(stdout, entry)
                    if marks == [None, None]:
                        status = "NO ANSWER"
                    elif False in marks:
                        status = "WRONG"
                    else:
                        status = "OK"
                        times.append((elapsed, year, day))

            label = "ERROR" if status.startswith("ERROR") else status
            tally[label] = tally.get(label, 0) + 1
            t = f"{elapsed:7.3f}s" if elapsed is not None else " " * 8
            p1, p2 = (MARK[m] for m in marks)
            print(f"  {year}/{day:02d}   {p1}  {p2}  {t}   {status}", flush=True)
    except KeyboardInterrupt:
        print("\nInterrupted.", file=sys.stderr)

    print()
    print("  " + ", ".join(f"{n} {k}" for k, n in sorted(tally.items())))
    if times:
        total = sum(t for t, *_ in times)
        slowest = sorted(times, reverse=True)[:5]
        print(f"  Total time (OK only): {total:.2f}s")
        print(
            "  Slowest: "
            + ", ".join(f"{year}/{day:02d} {t:.2f}s" for t, year, day in slowest)
        )

    return 0 if set(tally) <= {"OK"} else 1


if __name__ == "__main__":
    sys.exit(main())
