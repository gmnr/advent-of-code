#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day11 of 2019
"""

__author__ = "gmnr"
__license__ = "GPL"


from collections import defaultdict
from utilities import advent as aoc
from utilities.intcode import Intcode

with open("input.txt", "r") as f:
    data = f.read()


def run_robot(init=0):
    grid = defaultdict(int)
    grid[(0, 0)] = init

    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    idx = 0
    x, y = 0, 0

    vm = Intcode(data)
    process = vm.run()

    try:
        val = next(process)

        while not vm.halted:
            if val == Intcode.WAITING:

                curr_color = grid[(x, y)]
                val = process.send(curr_color)
                continue

            paint = val
            grid[(x, y)] = paint

            turn = next(process)
            if turn == 0:
                idx = (idx - 1) % 4
            else:
                idx = (idx + 1) % 4

            dx, dy = directions[idx]
            x += dx
            y += dy

            val = next(process)

    except StopIteration:
        pass
    return grid


# pt1
grid = run_robot()
print(len(grid))

# pt2
grid = run_robot(1)
white = [pos for pos, color in grid.items() if color == 1]
x_coords = [x for x, y in white]
y_coords = [y for x, y in white]

min_x, max_x = min(x_coords), max(x_coords)
min_y, max_y = min(y_coords), max(y_coords)

rows = [
    [grid[(x, y)] for x in range(min_x, max_x + 1)] for y in range(max_y, min_y - 1, -1)
]
print(aoc.ocr(rows, check=1))
