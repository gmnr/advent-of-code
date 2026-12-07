#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day10 2022
"""

__author__ = "gmnr"
__license__ = "GPL"


from collections import defaultdict
import utilities.advent as aoc

data = aoc.read_input()


def parse(data):
    cycles = defaultdict(int)
    reg = 1
    c = 0

    for l in data:
        if l.startswith("addx"):
            _, amt = l.split()
            for _ in range(2):
                c += 1
                cycles[c] = reg
            reg += int(amt)

        elif l.startswith("noop"):
            c += 1
            cycles[c] = reg

    return cycles


# pt 1
cycles = parse(data)
print(sum(x * cycles[x] for x in (20, 60, 100, 140, 180, 220)))

# pt 2
screen = []
for row in range(6):
    s = ""
    for c in range(40):
        pos = cycles[row * 40 + c + 1]
        s += "#" if abs(c - pos) <= 1 else "."
    screen.append(s)
print(aoc.ocr(screen))
