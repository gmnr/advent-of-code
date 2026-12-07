#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day 01
"""

__author__ = "gmnr"
__license__ = "GPL"


from itertools import combinations
from math import prod

with open("input.txt", "r") as f:
    data = f.read().split("\n")[:-1]

numbs = [int(x) for x in data]


def find2020(n):
    """The product of the n different entries that add up to 2020."""
    for entries in combinations(numbs, n):
        if sum(entries) == 2020:
            return prod(entries)


# part 1
print(find2020(2))
# part 2
print(find2020(3))
