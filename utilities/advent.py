#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Helper library for advent-of-code
"""

__author__ = "gmnr"
__license__ = "GPL"

import re
import operator
from itertools import chain, count
from collections import deque
from heapq import heappop, heappush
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


def mapt(function, *sequences) -> tuple:
    """`map`, with the result as a tuple."""
    return tuple(map(function, *sequences))


def ocr(rows, check="#") -> str:
    """Read the 6-pixel-high AoC capital letters drawn in `rows`."""

    glyphs = {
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
    g_letters = {
        tuple(row.ljust(5, ".") for row in glyph.split()): letter
        for letter, glyph in glyphs.items()
    }

    rows = ["".join("#" if c == check else "." for c in row) for row in rows]
    width = max(len(r) for r in rows)
    rows = [r.ljust(width, ".") for r in rows]
    letters = []
    for x in range(0, width, 5):
        cell = tuple(r[x : x + 5].ljust(5, ".") for r in rows)
        if any("#" in r for r in cell):
            letters.append(g_letters.get(cell, "?"))
    return "".join(letters)


# path finding
def bfs_search(start, end, grid, move_fn) -> int | None:
    """Breadth-first search, returns the number of steps to reach goal or None if there is no solution"""
    frontier = deque([(start, 0)])
    explored = set([start])

    while frontier:
        current, steps = frontier.popleft()

        if current == end:
            return steps

        for nxt in move_fn(current):
            if nxt not in explored and nxt in grid:
                frontier.append((nxt, steps + 1))
                explored.add(nxt)
    return None


def astar_search(start, end, move_fn, h_fn, cost_fn=lambda *_: 1):
    """A* search: the path from start to end as a list of steps, or None.

    A step counts as the goal when it equals `end` OR when h_fn(step, end) == 0,
    so h_fn can encode goals that only match part of the state (2016/24).
    Because of that, a constant-zero heuristic stops at `start`: for Dijkstra
    pass a heuristic that is 0 only at the goal.
    """
    # the counter breaks ties on f, so steps never get compared with each other
    tie = count()
    frontier = [(h_fn(start, end), next(tie), start)]
    previous = {start: None}
    path_cost = {start: 0}

    def build_path(step):
        path = []
        curr = step
        while curr is not None:
            path.append(curr)
            curr = previous[curr]
        return path[::-1]

    while frontier:
        f, _, step = heappop(frontier)

        if h_fn(step, end) == 0 or step == end:
            return build_path(step)

        if f > path_cost[step] + h_fn(step, end):
            continue

        for next_step in move_fn(step):
            g = path_cost[step] + cost_fn(step, next_step)
            if next_step not in path_cost or g < path_cost[next_step]:
                path_cost[next_step] = g
                previous[next_step] = step
                heappush(frontier, (g + h_fn(next_step, end), next(tie), next_step))

    return None
