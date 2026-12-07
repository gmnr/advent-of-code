#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day16 2022
"""

__author__ = "gmnr"
__license__ = "GPL"


import utilities.advent as aoc
import re

data = aoc.read_input()


def parse(data):
    graph, rates = {}, {}
    regex = r"\d+|[A-Z]{2}"

    for line in data:
        node, val, *path = re.findall(regex, line)
        graph[node] = path
        rates[node] = val

    return graph, rates


def score(rates, opened_valves):
    res = 0
    for valve, time in opened_valves.items():
        res += rates[valve] * time
    return res


# pt1
graph, rates = parse(data)
