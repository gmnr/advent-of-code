# 🎄 advent-of-code

Every December, a small elf moves into my terminal and refuses to leave until
the stars are collected. This repository is where I keep the evidence.

Python solutions for [Advent of Code](https://adventofcode.com), from 2015 to
whatever year it is when you read this, plus a small toolbox that fetches
inputs, remembers the right answers and tells me — with the brutal honesty only
a script can offer — which of my old solutions have quietly rotted.

## What's in the sack

```
2015/ … THIS YEAR/          one folder per year
  └── 01/ … 25/        one folder per day
        ├── day01.py   the solution (sometimes elegant, always honest)
        └── input.txt  my puzzle input
utilities/
  ├── advent.py        the main library for solving problems: parsing, grids, neighbours, ocr…
  ├── helper.py        shared constants, calendar rules and command line
  ├── get_input.py     download today's input and create the solution file
  ├── bulk_download.py download every input that's still missing
  ├── get_answers.py   the `cache` command
  ├── summary.py       the `summary` command
  ├── performance.py   prints lines of code and runtime under a solution
  └── intcode.py       you know why. 2019 knows why.
```

## Setup

You need [uv](https://docs.astral.sh/uv/) and Python 3.15.

```sh
uv sync
```

The tools that talk to adventofcode.com need your session cookie. Log in, copy
the `session` cookie from your browser and put it in `utilities/.cookie`. It's
git-ignored, because sharing it means sharing your account.

## The daily ritual

At midnight EST:

```sh
uv run python -m utilities.get_input              # today's puzzle
uv run python -m utilities.get_input -d 7         # day 7 of the current event
uv run python -m utilities.get_input 2016 -d 11   # a day from the archive
```

It downloads `input.txt`, creates `dayNN.py` from the template and opens the
puzzle in the browser. Then it's just you, the elf and the example that works
perfectly while the real input doesn't.

To fill every gap in one go (politely, one request every few seconds):

```sh
uv run python -m utilities.bulk_download          # every year
uv run python -m utilities.bulk_download 2018     # just one
```

To run a single solution, go to its folder:

```sh
cd 2026/04 && uv run python day04.py
```

## `cache` — remember the right answers

Advent of Code shows your accepted answers on the puzzle pages. `cache` reads
them and saves them in `utilities/.aoc_solutions.json`, so the truth is
available offline and at 3 a.m.

```sh
uv run cache                  # every year
uv run cache 2019 2020        # some years
uv run cache -c               # only the current event
uv run cache 2024 -d 17       # one day
```

Days already marked complete are skipped, so running it again only asks for
what's new. It waits a few seconds between requests: the elves are busy.

## `summary` — the moment of truth

Runs the solutions, checks what they print against the cached answers and times
each one.

```sh
uv run summary                # everything (go make a coffee)
uv run summary 2015 2016      # some years
uv run summary -c             # only the current event
uv run summary 2018 -d 14     # one day
```

```
  Year/Day  P1 P2     Time   Status
  2015/01   ★  ★    0.012s   OK
  2015/21   ★  ✘    0.019s   WRONG
  2015/22   ·  ·   15.003s   TIMEOUT
```

| Mark | Meaning                                          |
| ---- | ------------------------------------------------ |
| ★    | the cached answer is printed on a line by itself |
| ✘    | it isn't                                         |
| ·    | there's no cached answer for that part           |

| Status    | Meaning                                           |
| --------- | ------------------------------------------------- |
| `OK`      | every cached answer was found                     |
| `WRONG`   | at least one wasn't                               |
| `TIMEOUT` | still running after 15 seconds: it's been stopped |
| `MISSING` | there's no `dayNN.py`                             |

At the end you get a count for each status, the total time of the passing days
and the five slowest. The exit code is 0 only when everything is `OK`.

## License

GPL. Take what you like, but the stars are mine.
