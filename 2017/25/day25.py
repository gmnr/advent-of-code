#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day25 2017
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import performance, advent as aoc
from collections import defaultdict as dd
import re

data = aoc.read_input(sep="\n\n")


def blueprint(data):
    header, *blocks = data
    start = re.search(r"Begin in state (\w)", header).group(1)
    steps = aoc.ints(header)[0]

    machine = {}
    for block in blocks:
        state = re.search(r"In state (\w)", block).group(1)
        writes = aoc.ints(block)
        moves = [1 if m == "right" else -1 for m in re.findall(r"(left|right)", block)]
        nexts = re.findall(r"Continue with state (\w)", block)
        machine[state] = [
            (writes[1], moves[0], nexts[0]),
            (writes[3], moves[1], nexts[1]),
        ]
    return start, steps, machine


def turing(machine, state, steps):
    tape = dd(int)
    c = 0
    for _ in range(steps):
        tape[c], move, state = machine[state][tape[c]]
        c += move
    return sum(tape.values())


# pt 1
start, steps, machine = blueprint(data)
print(turing(machine, start, steps))
performance.report()
