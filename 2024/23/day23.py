#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day23 2024
"""

__author__ = "gmnr"
__license__ = "GPL"


import utilities.advent as aoc
from collections import defaultdict
from itertools import combinations

data = aoc.read_input()
conn = defaultdict(set)
for l in data:
    c1, c2 = l.split("-")
    conn[c1].add(c2)
    conn[c2].add(c1)

# pt 1
res = 0
for a, b, c in combinations(conn.keys(), 3):
    if a.startswith("t") or b.startswith("t") or c.startswith("t"):
        if a in conn[b] and a in conn[c] and b in conn[c]:
            res += 1
print(res)


# pt 2
def cliques(r, p, x):
    if not p and not x:
        yield r
        return
    pivot = max(p | x, key=lambda v: len(conn[v] & p))
    for v in list(p - conn[pivot]):
        yield from cliques(r | {v}, p & conn[v], x & conn[v])
        p.remove(v)
        x.add(v)


largest_subgraph = max(cliques(set(), set(conn), set()), key=len)
print(",".join(sorted(largest_subgraph)))
