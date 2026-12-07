#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day18 2024
"""

__author__ = "gmnr"
__license__ = "GPL"


import utilities.advent as aoc
from collections import deque

data = aoc.read_input()
corrupted = [aoc.ints(x) for x in data]

start = (0, 0)
end = (70, 70)

grid = set()
for y in range(71):
    for x in range(71):
        grid.add((x, y))


def shortest(free):
    """Breadth-first: the fewest steps from start to end, or None if blocked."""
    steps = {start: 0}
    frontier = deque([start])
    while frontier:
        curr = frontier.popleft()
        if curr == end:
            return steps[curr]
        for nxt in aoc.neighbors(curr):
            if nxt in free and nxt not in steps:
                steps[nxt] = steps[curr] + 1
                frontier.append(nxt)
    return None


def blocked(n):
    return shortest(grid - set(corrupted[:n])) is None


# pt 1
print(shortest(grid - set(corrupted[:1024])))

# pt 2
# binary search for the first number of fallen bytes that cuts the way off
lo, hi = 1024, len(corrupted)
while lo < hi:
    mid = (lo + hi) // 2
    if blocked(mid):
        hi = mid
    else:
        lo = mid + 1
print(",".join(map(str, corrupted[lo - 1])))
