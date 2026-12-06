#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day01 2017
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import performance, advent as aoc

data = aoc.read_input()[0]


def captcha(digits, offset):
    """Sum the digits that match the one `offset` places ahead (wrapping around)."""
    n = len(digits)
    return sum(int(d) for i, d in enumerate(digits) if d == digits[(i + offset) % n])


# pt 1
print(captcha(data, 1))

# pt 2
print(captcha(data, len(data) // 2))
performance.report()
