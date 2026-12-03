#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day01 2026
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import performance, advent as aoc
from collections import Counter
from math import prod

data = aoc.read_input()
most_common = Counter(data).most_common()

# pt 1
print(prod(int(x[0]) for x in most_common[:3]))

# pt 2
print(prod(int(x[0]) for x in most_common[-3:]))
performance.report()
