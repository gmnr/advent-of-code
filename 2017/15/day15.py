#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day 15 2017
"""

__author__ = "gmnr"
__license__ = "GPL"


import re

with open("input.txt", "r") as f:
    v_A, v_B = map(int, re.findall(r"\d+", f.read()))

M = 2147483647


def judge(a, b, pairs, mult_a=1, mult_b=1):
    """Count pairs whose low 16 bits match; each generator only hands over
    values that are multiples of mult_a / mult_b."""
    matches = 0
    for _ in range(pairs):
        a = a * 16807 % M
        while a % mult_a:
            a = a * 16807 % M
        b = b * 48271 % M
        while b % mult_b:
            b = b * 48271 % M
        matches += (a & 0xFFFF) == (b & 0xFFFF)
    return matches


# pt 1
print(judge(v_A, v_B, 40_000_000))

# pt 2
print(judge(v_A, v_B, 5_000_000, 4, 8))
