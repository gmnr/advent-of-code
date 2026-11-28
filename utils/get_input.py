#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Download the advent-of-code input for a day and create the solution template.
"""

__author__ = "gmnr"
__license__ = "GPL"


import sys
from datetime import date
from pathlib import Path

import requests

UTILS = Path(__file__).resolve().parent
ROOT = UTILS.parent
TIMEOUT = 15


def template(year, day):
    return f'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day{day:02d} {year}
"""

__author__ = "gmnr"
__license__ = "GPL"


import helper.advent as aoc

test = """"""

data = aoc.read_input()
print(data)
'''


def download(year, day):
    """The input text, or exit with the reason it is not available."""
    cookie_file = UTILS / ".cookie"
    if not cookie_file.exists():
        sys.exit(
            f"Missing {cookie_file}: put your adventofcode.com session cookie there"
        )

    url = f"https://adventofcode.com/{year}/day/{day}/input"
    try:
        r = requests.get(
            url, cookies={"session": cookie_file.read_text().strip()}, timeout=TIMEOUT
        )
    except requests.RequestException as e:
        sys.exit(f"Could not reach adventofcode.com: {e}")

    if r.status_code != 200:
        reason = " ".join(r.text.split())[:120]
        sys.exit(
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
        text = download(year, day)
        folder.mkdir(parents=True, exist_ok=True)
        input_file.write_text(text)
        print(f"Data fetched: input.txt written in {year}/{day:02d}")

    if not solution.exists():
        solution.write_text(template(year, day))
        print(f"Python file: created template day{day:02d}.py")


if __name__ == "__main__":
    main()
