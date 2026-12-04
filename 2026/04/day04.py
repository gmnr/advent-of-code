#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day04 2026
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import performance, advent as aoc
from collections import Counter

data = aoc.read_input()


def cost(s):
    for p in range(1, len(s) + 1):
        slot = {}
        for i, c in enumerate(s):
            if c == "?":
                continue
            if i % p in slot and slot[i % p] != c:
                break
            slot[i % p] = c
        else:
            return p


# pt 1
total_cost = 0
for p in data:
    total_cost += cost(p)
print(total_cost)

# pt 2
new_barcode = "".join(data)
print(cost(new_barcode))
performance.report()
