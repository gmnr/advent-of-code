#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day 13 2017
"""

__author__ = "gmnr"
__license__ = "GPL"


from itertools import count

with open("input.txt", "r") as f:
    data = f.read().splitlines()

# a scanner of range r is back at the top every 2 * (r - 1) picoseconds
layers = []
for line in data:
    depth, rng = map(int, line.split(": "))
    layers.append((depth, rng, 2 * (rng - 1)))

# pt 1
print(sum(depth * rng for depth, rng, period in layers if depth % period == 0))

# pt 2
delay = next(
    delay
    for delay in count()
    if all((delay + depth) % period for depth, _, period in layers)
)
print(delay)
