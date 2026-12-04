#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Download the advent-of-code input for a day and create the solution template.
"""

__author__ = "gmnr"
__license__ = "GPL"


import sys
import subprocess
import requests

from utilities.helper import (
    COOKIE,
    ROOT,
    TIMEOUT,
    aoc_now,
    latest_year,
    parse_args,
    puzzle_url,
    unlocked_days,
)


class InputNotAvailable(Exception):
    """The input could not be downloaded"""


def template(year, day):
    return f'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day{day:02d} {year}
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import performance, advent as aoc

test = """"""

data = aoc.read_input()
print(data)


performance.report()
'''


def open_page(year, day):
    """Open the puzzle page for `year`/`day` in the default browser."""
    url = puzzle_url(year, day)
    subprocess.run(["open", url], check=False)


def download(year, day):
    """The input text for `year`/`day`, or InputNotAvailable with the reason."""
    if not COOKIE.exists():
        raise InputNotAvailable(
            f"Missing {COOKIE}: put your adventofcode.com session cookie there"
        )

    url = f"{puzzle_url(year, day)}/input"
    try:
        r = requests.get(
            url, cookies={"session": COOKIE.read_text().strip()}, timeout=TIMEOUT
        )
    except requests.RequestException as e:
        raise InputNotAvailable(f"Could not reach adventofcode.com: {e}") from e

    if r.status_code != 200:
        reason = " ".join(r.text.split())[:120]
        raise InputNotAvailable(
            f"Input for {year}/{day:02d} not available ({r.status_code}): {reason}"
        )
    return r.text


def main():
    args = parse_args(__doc__, verb="fetch", default="the current event")
    if len(args.years) > 1:
        sys.exit("Give at most one year: this script fetches a single day")
    now = aoc_now()
    year = args.years[0] if args.years else latest_year(now)

    if args.day is not None:
        day = args.day
    elif args.years:
        sys.exit(f"Which day of {year}? Pass it with -d")
    elif now.month == 12 and now.day <= unlocked_days(year, now):
        day = now.day
    else:
        print("There are no challenges today!")
        return

    folder = ROOT / str(year) / f"{day:02d}"
    input_file = folder / "input.txt"
    solution = folder / f"day{day:02d}.py"

    if input_file.exists():
        print(f"Input already downloaded in {year}/{day:02d}")
    else:
        try:
            text = download(year, day)
        except InputNotAvailable as e:
            sys.exit(str(e))
        folder.mkdir(parents=True, exist_ok=True)
        input_file.write_text(text)
        print(f"Data fetched: input.txt written in {year}/{day:02d}")

    if not solution.exists():
        solution.write_text(template(year, day))
        print(f"Python file: created template day{day:02d}.py")

    open_page(year, day)


if __name__ == "__main__":
    main()
