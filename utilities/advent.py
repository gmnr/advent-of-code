#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Helper library for advent-of-code
"""

__author__ = "gmnr"
__license__ = "GPL"

import re
from itertools import chain
from pathlib import Path


# input
def read_input(parser=str, sep="\n") -> tuple:
    """Split the puzzle input on `sep` and apply `parser` to every piece."""
    import __main__

    test_case = getattr(__main__, "test", None)
    input = test_case if test_case else Path("input.txt").read_text()
    return tuple(parser(x) for x in input.rstrip().split(sep))


# atomic operations
def ints(text) -> tuple:
    """A tuple of all the integers in text, ignoring non-number characters."""
    return tuple(map(int, re.findall(r"-?[0-9]+", text)))


def words(text) -> list:
    """A list of all the alphabetic words in text, ignoring non-letters."""
    return re.findall(r"[a-zA-Z]+", text)


def minmax(numbers) -> tuple:
    """A tuple of the (minimum, maximum) of numbers."""
    numbers = list(numbers)
    return min(numbers), max(numbers)


def first(iterable, default=None):
    """Return first item in iterable, or default."""
    return next(iter(iterable), default)


flatten = chain.from_iterable


def lprint(arg) -> None:
    """Print iterable in lines"""
    print(*arg, sep="\n")


# work with matrix and grids
def tee(matrix) -> list:
    """Transpose a matrix"""
    return list(zip(*matrix))


def rotate90(matrix) -> list:
    """Rotate a list of arrays by 90 deg"""
    new = []
    for c in range(len(matrix[0])):
        new_row = [row[c] for row in matrix][::-1]
        new.append(new_row)
    return new


def to_grid(arr) -> dict:
    """Return ascii representation of grid into a dict"""
    grid = {}
    for y, line in enumerate(arr):
        for x, c in enumerate(line):
            grid[(x, y)] = c
    return grid


def neighbors(coord, n=4):
    """Generate 4, 8, 9 points around the given `coord`"""
    x, y = coord
    nb = ((0, 1), (1, 0), (0, -1), (-1, 0))
    if n == 4:
        pass
    elif n == 8:
        nb = ((1, 1), (1, -1), (-1, 1), (-1, -1)) + nb
    elif n == 9:
        nb = ((1, 1), (1, -1), (-1, 1), (-1, -1), (0, 0)) + nb
    else:
        raise ValueError(f"n must be 4, 8 or 9, not {n}")
    yield from ((x + dx, y + dy) for dx, dy in nb)


def manhattan_dist(a, b) -> int:
    """Calculate manhattan distance between two points"""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def euclidean_dist(a, b) -> float:
    """Euclidean (L2) distance between two points."""
    d = sum((pi - qi) ** 2 for pi, qi in zip(a, b)) ** 0.5
    return int(d) if d.is_integer() else d


def ocr(rows, check="#") -> str:
    """Read the AoC capital letters drawn in `rows`."""

    small = {
        "A": ".##. #..# #..# #### #..# #..#",
        "B": "###. #..# ###. #..# #..# ###.",
        "C": ".##. #..# #... #... #..# .##.",
        "E": "#### #... ###. #... #... ####",
        "F": "#### #... ###. #... #... #...",
        "G": ".##. #..# #... #.## #..# .###",
        "H": "#..# #..# #### #..# #..# #..#",
        "J": "..## ...# ...# ...# #..# .##.",
        "K": "#..# #.#. ##.. #.#. #.#. #..#",
        "L": "#... #... #... #... #... ####",
        "O": ".##. #..# #..# #..# #..# .##.",
        "P": "###. #..# #..# ###. #... #...",
        "R": "###. #..# #..# ###. #.#. #..#",
        "S": ".### #... #... .##. ...# ###.",
        "U": "#..# #..# #..# #..# #..# .##.",
        "Y": "#...# #...# .#.#. ..#.. ..#.. ..#..",
        "Z": "#### ...# ..#. .#.. #... ####",
    }
    large = {
        "A": "..##.. .#..#. #....# #....# #....# ###### #....# #....# #....# #....#",
        "B": "#####. #....# #....# #....# #####. #....# #....# #....# #....# #####.",
        "C": ".####. #....# #..... #..... #..... #..... #..... #..... #....# .####.",
        "E": "###### #..... #..... #..... #####. #..... #..... #..... #..... ######",
        "F": "###### #..... #..... #..... #####. #..... #..... #..... #..... #.....",
        "G": ".####. #....# #..... #..... #..... #..### #....# #....# #...## .###.#",
        "H": "#....# #....# #....# #....# ###### #....# #....# #....# #....# #....#",
        "J": "...### ....#. ....#. ....#. ....#. ....#. ....#. #...#. #...#. .###..",
        "K": "#....# #...#. #..#.. #.#... ##.... ##.... #.#... #..#.. #...#. #....#",
        "L": "#..... #..... #..... #..... #..... #..... #..... #..... #..... ######",
        "N": "#....# ##...# ##...# #.#..# #.#..# #..#.# #..#.# #...## #...## #....#",
        "P": "#####. #....# #....# #....# #####. #..... #..... #..... #..... #.....",
        "R": "#####. #....# #....# #....# #####. #..#.. #...#. #...#. #....# #....#",
        "X": "#....# #....# .#..#. .#..#. ..##.. ..##.. .#..#. .#..#. #....# #....#",
        "Z": "###### .....# .....# ....#. ...#.. ..#... .#.... #..... #..... ######",
    }
    fonts = {6: (small, 5), 10: (large, 8)}
    if len(rows) not in fonts:
        raise ValueError(f"no font is {len(rows)} rows high (only 6 or 10)")
    glyphs, pitch = fonts[len(rows)]
    g_letters = {
        tuple(row.ljust(pitch, ".") for row in glyph.split()): letter
        for letter, glyph in glyphs.items()
    }

    rows = ["".join("#" if c == check else "." for c in row) for row in rows]
    width = max(len(r) for r in rows)
    rows = [r.ljust(width, ".") for r in rows]
    letters = []
    for x in range(0, width, pitch):
        cell = tuple(r[x : x + pitch].ljust(pitch, ".") for r in rows)
        if any("#" in r for r in cell):
            letters.append(g_letters.get(cell, "?"))
    return "".join(letters)
