#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day06 2026
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import performance, advent as aoc
from collections import defaultdict, deque
from itertools import product

data = aoc.read_input()

lights = defaultdict(set)
for line in data:
    target, *others = aoc.ints(line)

    for o in (abs(x) for x in others):
        lights[target].add(o)
        lights[o].add(target)


def calculate_distances(start):
    dist = {start: 0}
    frontier = deque([start])
    while frontier:
        u = frontier.popleft()
        for v in lights[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                frontier.append(v)
    return dist


# pt 1
corners = [n for n, nb in lights.items() if len(nb) == 2]
dists = [calculate_distances(c) for c in corners]
centre = next(n for n in lights if len({d[n] for d in dists}) == 1)
print(centre)

# pt 2
a, *other_corners = corners
distance_a = calculate_distances(a)

b = min(other_corners)
distance_b = calculate_distances(b)
side = distance_a[b]

orientations = list(product((False, True), (1, -1), (1, -1)))
anchors = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}

coords = {}
for node in lights:
    x = (distance_a[node] - distance_b[node] + side) // 2
    coords[node] = (x, distance_a[node] - x)


def place_node(node, orient, offset):
    swap, sx, sy = orient
    x, y = coords[node]
    if swap:
        x, y = y, x
    return sx * x + offset[0], sy * y + offset[1]


for orient in orientations:
    x, y = place_node(1, orient, (0, 0))
    offset = (anchors[1][0] - x, anchors[1][1] - y)

    if all(place_node(node, orient, offset) == pos for node, pos in anchors.items()):
        target = place_node(2026, orient, offset)
        break
print(",".join((str(x) for x in target)))
performance.report()
