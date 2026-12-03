#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day02 2026
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import performance, advent as aoc
from collections import Counter
from itertools import cycle

data = aoc.read_input()[0]

waypoints = "roygbv"
prod = []
for _ in range(len(waypoints)):
    prod.extend(tuple((waypoints[0], waypoints[x])) for x in range(len(waypoints)))
    waypoints = waypoints[1:] + waypoints[0]
scores = [6, 1, 2, 3, 4, 5]
mapped = {k: v for k, v in zip(prod, cycle(scores))}

# pt 1
cnt = 0
current = "r"
for char in data:
    cnt += mapped[(current, char)]
    current = char
print(cnt)

# pt 2
available = Counter(data)

cnt = 0
current = "r"
while True:
    char, rest = max(available.items(), key=lambda x: mapped[(current, x[0])])
    available[char] -= 1
    cnt += mapped[(current, char)]
    current = char

    available = {k: v for k, v in available.items() if v > 0}
    if available == {}:
        break
print(cnt)
performance.report()
