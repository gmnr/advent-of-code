#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day24 2016
"""

__author__ = "gmnr"
__license__ = "GPL"


import utilities.advent as aoc
from collections import deque
from itertools import permutations

data = aoc.read_input()
maze = set()
points = {}

for y, line in enumerate(data):
    for x, char in enumerate(line):
        if char == "#":
            continue
        maze.add((x, y))
        if char.isdigit():
            points[int(char)] = (x, y)


def distances_from(start):
    """Breadth-first: steps from `start` to every open cell."""
    dist = {start: 0}
    frontier = deque([start])
    while frontier:
        curr = frontier.popleft()
        for nxt in aoc.neighbors(curr):
            if nxt in maze and nxt not in dist:
                dist[nxt] = dist[curr] + 1
                frontier.append(nxt)
    return dist


# steps between every pair of numbered points
dist = {}
for a, pos in points.items():
    reach = distances_from(pos)
    for b, other in points.items():
        dist[a, b] = reach[other]


def shortest_route(back_home=False):
    """Try every order of the points after 0 and keep the shortest walk."""
    best = float("inf")
    for order in permutations(p for p in points if p != 0):
        route = (0, *order, 0) if back_home else (0, *order)
        best = min(best, sum(dist[a, b] for a, b in zip(route, route[1:])))
    return best


# pt 1
print(shortest_route())

# pt 2
print(shortest_route(back_home=True))
