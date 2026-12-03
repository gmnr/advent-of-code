#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day03 2026
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import performance, advent as aoc
from collections import defaultdict
from itertools import combinations

data = aoc.read_input()

grid = set()
xs = defaultdict(list)
for y, line in enumerate(data):
    for x, char in enumerate(line):

        if char == "#":
            grid.add((x, y))
            xs[y].append(x)

# pt 1
checked_squares = set()
for p in grid:
    x, y = p

    candidates = xs[y]

    for c in candidates:
        dist = abs(x - c)

        p1 = x, y
        p2 = x + dist, y
        p3 = x + dist, y + dist
        p4 = x, y + dist

        point = p1, p2, p3, p4

        if p1 in grid and p2 in grid and p3 in grid and p4 in grid:
            square = frozenset([p1, p2, p3, p4])
            if len(square) == 4:
                checked_squares.add(square)

print(len(checked_squares))

# pt 2
rotated_squares = set()
for p1, p2 in combinations(grid, 2):
    x1, y1 = p1
    x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1

    for rx, ry in ((-dy, dx), (dy, -dx)):
        p3 = x2 + rx, y2 + ry
        p4 = x1 + rx, y1 + ry

        if p3 in grid and p4 in grid:
            square = frozenset([p1, p2, p3, p4])
            rotated_squares.add(square)

print(len(rotated_squares))
performance.report()
