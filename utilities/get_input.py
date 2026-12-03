#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Download the advent-of-code input for a day and create the solution template.
"""

__author__ = "gmnr"
__license__ = "GPL"


import sys
import subprocess
from datetime import date
from pathlib import Path

import requests

UTILITIES = Path(__file__).resolve().parent
ROOT = UTILITIES.parent
COOKIE = UTILITIES / ".cookie"
TIMEOUT = 15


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
    url = f"https://adventofcode.com/{year}/day/{day}"
    subprocess.run(["open", url], check=False)


def download(year, day):
    """The input text for `year`/`day`, or InputNotAvailable with the reason."""
    if not COOKIE.exists():
        raise InputNotAvailable(
            f"Missing {COOKIE}: put your adventofcode.com session cookie there"
        )

    url = f"https://adventofcode.com/{year}/day/{day}/input"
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
    if len(sys.argv) == 3:
        year, day = int(sys.argv[1]), int(sys.argv[2])
    else:
        today = date.today()
        if today.month != 12 or today.day > 12:
            print("There are no challenges today!")
            return
        year, day = today.year, today.day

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
