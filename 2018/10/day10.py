#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day10 2018
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import advent as aoc

points = aoc.read_input(aoc.ints)


def positions(t):
    """Where every point is after t seconds."""
    return {(x + vx * t, y + vy * t) for x, y, vx, vy in points}


def box_size(t):
    xs, ys = zip(*positions(t))
    return max(xs) - min(xs) + max(ys) - min(ys)


def message(t):
    """The sky at time t, cropped to the lit points, as rows of # and ."""
    sky = positions(t)
    xs, ys = zip(*sky)
    return [
        "".join("#" if (x, y) in sky else "." for x in range(min(xs), max(xs) + 1))
        for y in range(min(ys), max(ys) + 1)
    ]


t = 0
while box_size(t + 1) < box_size(t):
    t += 1

# pt 1
print(aoc.ocr(message(t)))

# pt 2
print(t)
