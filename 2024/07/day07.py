#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day07 2024
"""

__author__ = "gmnr"
__license__ = "GPL"


import utilities.advent as aoc

data = [(res, nums) for res, *nums in aoc.read_input(aoc.ints)]


def solvable(target, nums, concat=False):
    """Undo the last operation: each operator only fits under its own condition."""
    *rest, last = nums
    if not rest:
        return target == last
    if target > last and solvable(target - last, rest, concat):
        return True
    if target % last == 0 and solvable(target // last, rest, concat):
        return True
    if concat:
        t, l = str(target), str(last)
        if (
            len(t) > len(l)
            and t.endswith(l)
            and solvable(int(t[: -len(l)]), rest, concat)
        ):
            return True
    return False


# pt 1
print(sum(res for res, nums in data if solvable(res, nums)))

# pt 2
print(sum(res for res, nums in data if solvable(res, nums, concat=True)))
