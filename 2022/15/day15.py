#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day15 2022
"""

__author__ = "gmnr"
__license__ = "GPL"


import utilities.advent as aoc

scan = [[(sx, sy), (bx, by)] for sx, sy, bx, by in aoc.read_input(parser=aoc.ints)]
beacons = set([x[1] for x in scan])
sensors = [(s, aoc.manhattan_dist(s, b)) for s, b in scan]


def diamond(scan, d, target):
    """The x range a sensor covers on row `target`, or None."""
    sx, sy = scan
    delta = d - abs(sy - target)
    if delta < 0:
        return None
    return sx - delta, sx + delta


def merge(ranges):
    """Overlapping or touching ranges joined together."""
    merged = []
    for lo, hi in sorted(ranges):
        if merged and lo <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], hi)
        else:
            merged.append([lo, hi])
    return merged


def frequency(p):
    px, py = p
    return px * 4_000_000 + py


def covered(p):
    return any(aoc.manhattan_dist(s, p) <= d for s, d in sensors)


# pt 1
target = 2_000_000
ranges = [r for s, d in sensors if (r := diamond(s, d, target))]
cells = sum(hi - lo + 1 for lo, hi in merge(ranges))
beacons_on_line = len([x for x in beacons if x[1] == target])
print(cells - beacons_on_line)

# pt 2
lim = 4_000_000
rising, falling = set(), set()
for (sx, sy), d in sensors:
    rising |= {sy - sx + d + 1, sy - sx - d - 1}
    falling |= {sy + sx + d + 1, sy + sx - d - 1}

crossings = (
    ((b - a) // 2, (a + b) // 2) for a in rising for b in falling if (b - a) % 2 == 0
)
p = next(
    p for p in crossings if 0 <= p[0] <= lim and 0 <= p[1] <= lim and not covered(p)
)
print(frequency(p))
