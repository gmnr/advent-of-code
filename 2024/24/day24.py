#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day24 2024
"""

__author__ = "gmnr"
__license__ = "GPL"


import utilities.advent as aoc

test = """"""

init, gates = aoc.read_input(sep="\n\n")
wires = {}

for val in init.splitlines():
    k, v = val.split(": ")
    wires[k] = int(v)

operations = []
for g in gates.splitlines():
    v1, op, v2, _, res = g.split()
    operations.append((v1, v2, op, res))

while operations:

    for i, op in enumerate(operations):
        v1, v2 = op[:2]
        if v1 in wires and v2 in wires:
            break

    op = operations.pop(i)
    v1, v2, op, res = op

    if op == "AND":
        r = wires[v1] & wires[v2]
    elif op == "OR":
        r = wires[v1] | wires[v2]
    else:
        r = wires[v1] ^ wires[v2]

    wires[res] = r

# pt 1
zetas = {k: v for k, v in wires.items() if k.startswith("z")}
zetas_keys = sorted(zetas.keys(), reverse=True)
res = ""
for k in zetas_keys:
    res += str(zetas[k])
print(int(res, 2))
