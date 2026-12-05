#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day25 2023
"""

__author__ = "gmnr"
__license__ = "GPL"


import utilities.advent as aoc
from collections import defaultdict, deque

data = aoc.read_input()

graph = defaultdict(set)

for line in data:
    parent, children = line.split(": ")
    for c in children.split():
        graph[parent].add(c)
        graph[c].add(parent)


def min_cut(graph, source, sink, limit=3):
    flow = defaultdict(int)
    for paths in range(limit + 1):
        prev = {source: None}
        queue = deque([source])
        while queue and sink not in prev:
            u = queue.popleft()
            for v in graph[u]:
                if v not in prev and flow[u, v] < 1:
                    prev[v] = u
                    queue.append(v)
        if sink not in prev:
            return paths, set(prev)
        v = sink
        while prev[v] is not None:
            u = prev[v]
            flow[u, v] += 1
            flow[v, u] -= 1
            v = u
    return limit + 1, None


# pt1
source, *others = graph
for sink in others:
    cut, side = min_cut(graph, source, sink)
    if cut == 3:
        print(len(side) * (len(graph) - len(side)))
        break
