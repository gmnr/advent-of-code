#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day02 2017
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import performance, advent as aoc
from itertools import permutations

data = aoc.read_input(aoc.ints)


def even_division(row):
    """The quotient of the only two numbers in `row` that divide evenly."""
    for a, b in permutations(row, 2):
        if a % b == 0:
            return a // b


# pt 1
print(sum(max(row) - min(row) for row in data))

# pt 2
print(sum(even_division(row) for row in data))
performance.report()
