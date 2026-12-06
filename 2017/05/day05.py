#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day 05 2017
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import advent as aoc

data = aoc.read_input()


def part1(data):
    data = [int(x) for x in data]
    steps = 0
    p = 0
    n = 0
    while True:
        try:
            n = data[p]
            data[p] += 1
            p += n
            steps += 1
        except IndexError:
            return steps


def part2(data):
    data = [int(x) for x in data]
    steps = 0
    p = 0
    n = 0
    while True:
        try:
            n = data[p]
            if data[p] >= 3:
                data[p] -= 1
            else:
                data[p] += 1
            p += n
            steps += 1
        except IndexError:
            return steps


# pt 1
print(part1(data))
# pt 2
print(part2(data))
