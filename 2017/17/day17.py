#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day17 2017
"""

__author__ = "gmnr"
__license__ = "GPL"


from collections import deque

with open("input.txt", "r") as f:
    step = int(f.read().rstrip())

# pt 1: 2017 inserts, small enough to build the buffer
buf = deque([0])
for i in range(1, 2018):
    buf.rotate(-step)
    buf.append(i)
print(buf[0])

# pt 2: 0 never moves (it stays at index 0), so only track the insert
# position and remember the last value written at index 1
pos, i, after_zero = 0, 1, None
while i <= 50_000_000:
    pos = (pos + step) % i + 1
    if pos == 1:
        after_zero = i
    # the next inserts that don't wrap around can't land on index 1: skip them
    skip = (i - pos) // step
    pos += skip * (step + 1)
    i += skip + 1
print(after_zero)
