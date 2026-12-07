#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day13 2021
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import advent as aoc

coords, folds = aoc.read_input(sep="\n\n")


def parse(folds):
    i = []
    for f in folds.splitlines():
        *_, inst = f.split()
        v, val = inst.split("=")
        if v == "x":
            v = True
        else:
            v = False
        i.append((v, int(val)))
    return i


def fold(paper, vert, ax):
    folded = set()

    for x, y in paper:
        if vert:
            if x > ax:
                x = ax - (x - ax)
        elif y > ax:
            y = ax - (y - ax)
        folded.add((x, y))
    return folded


paper = set()
for c in coords.splitlines():
    paper.add(tuple(map(int, c.split(","))))

first, *others = parse(folds)
paper = fold(paper, *first)
print(len(paper))

for i in others:
    paper = fold(paper, *i)

maxx = max(p[0] for p in paper)
maxy = max(p[1] for p in paper)
rows = [[(x, y) in paper for x in range(maxx + 1)] for y in range(maxy + 1)]
print(aoc.ocr(rows, check=True))
