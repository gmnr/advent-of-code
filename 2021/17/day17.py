#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day17 2021
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import advent as aoc

x1, x2, y1, y2 = aoc.read_input(aoc.ints)[0]


def launch(v_x, v_y):
    """The highest y reached if the probe ends up in the target, else None."""
    x = y = top = 0
    while x <= x2 and y >= y1:
        x += v_x
        y += v_y
        v_x -= v_x > 0
        v_y -= 1
        top = max(top, y)
        if x1 <= x <= x2 and y1 <= y <= y2:
            return top
    return None


hits = [
    top
    for v_x in range(x2 + 1)
    for v_y in range(y1, -y1)
    if (top := launch(v_x, v_y)) is not None
]

# pt 1
print(max(hits))

# pt 2
print(len(hits))
