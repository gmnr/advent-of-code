#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day05 2026
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import performance, advent as aoc
from itertools import product
from collections import deque

data = aoc.read_input()[0]

operations = []
for op in data.split(" "):
    operations.append(op[1:-1])


def press(display, op):
    if op.isdigit():
        display += op

    elif op.startswith("*"):
        try:
            mul = int(op[-1])
            display = str(int(display) * mul)
        except ValueError:
            pass

    elif op.startswith("/"):
        try:
            div = int(op[-1])
            display = str(int(display) // div)
        except ValueError:
            pass

    elif "->" in op:
        seek, to_replace = op.split("->")
        display = display.replace(seek, to_replace)

    elif op == "bksp":
        display = display[:-1]

    elif "oct" in op:
        try:
            display = oct(int(display))[2:]
        except ValueError:
            pass

    return str(int(display)) if display != "" else "0"


# pt1
combos = product(operations, repeat=3)

numbers = set()
for combo in combos:
    display = "0"
    for c in combo:
        display = press(display, c)
    numbers.add(display)
print(sum(int(n) for n in numbers))

# pt2
seen = {"0"}
frontier = deque(["0"])
while frontier:
    display = frontier.popleft()
    for op in operations:
        new = press(display, op)
        if len(new) > 4:
            continue
        if new not in seen:
            seen.add(new)
            frontier.append(new)

print(sum(int(n) for n in seen))
performance.report()
