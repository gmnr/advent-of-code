#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day14 2018
"""

__author__ = "gmnr"
__license__ = "GPL"


with open("input.txt", "r") as f:
    data = f.read().strip()

target = bytes(int(c) for c in data)
BATCH = 1_000_000

scores = bytearray([3, 7])
elf1, elf2 = 0, 1
checked = 0
while True:
    for _ in range(BATCH):
        a, b = scores[elf1], scores[elf2]
        total = a + b
        if total >= 10:
            scores.append(1)
            scores.append(total - 10)
        else:
            scores.append(total)
        n = len(scores)
        elf1 = (elf1 + a + 1) % n
        elf2 = (elf2 + b + 1) % n
    found = scores.find(target, max(0, checked - len(target)))
    if found != -1:
        break
    checked = len(scores)

# pt1
start = int(data)
print("".join(map(str, scores[start : start + 10])))

# pt2
print(found)
