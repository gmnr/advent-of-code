#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day23 2021
"""

__author__ = "gmnr"
__license__ = "GPL"


import re
from heapq import heappop, heappush

with open("input.txt", "r") as f:
    diagram = f.read().splitlines()

ENERGY = {"A": 1, "B": 10, "C": 100, "D": 1000}
DOORS = (2, 4, 6, 8)
STOPS = [x for x in range(11) if x not in DOORS]


def parse(lines):
    """Rooms as tuples read from top to bottom, one per kind A..D."""
    rows = [re.findall(r"[A-D]", line) for line in lines]
    rows = [r for r in rows if r]
    return tuple(zip(*rows))


def moves(hall, rooms):
    """Every (cost, hall, rooms) reachable with a single move."""
    for x, who in enumerate(hall):
        if who == ".":
            continue
        r = "ABCD".index(who)
        room = rooms[r]
        if any(c not in (".", who) for c in room):
            continue
        door = DOORS[r]
        step = 1 if door > x else -1
        if any(hall[i] != "." for i in range(x + step, door + step, step)):
            continue
        slot = room.count(".") - 1
        cost = (abs(door - x) + slot + 1) * ENERGY[who]
        new_room = room[:slot] + (who,) + room[slot + 1 :]
        new_hall = hall[:x] + (".",) + hall[x + 1 :]
        yield cost, new_hall, rooms[:r] + (new_room,) + rooms[r + 1 :]

    for r, room in enumerate(rooms):
        kind = "ABCD"[r]
        if all(c in (".", kind) for c in room):
            continue
        slot = next(i for i, c in enumerate(room) if c != ".")
        who = room[slot]
        door = DOORS[r]
        for x in STOPS:
            lo, hi = min(x, door), max(x, door)
            if any(hall[i] != "." for i in range(lo, hi + 1)):
                continue
            cost = (abs(door - x) + slot + 1) * ENERGY[who]
            new_room = room[:slot] + (".",) + room[slot + 1 :]
            new_hall = hall[:x] + (who,) + hall[x + 1 :]
            yield cost, new_hall, rooms[:r] + (new_room,) + rooms[r + 1 :]


def least_energy(rooms):
    depth = len(rooms[0])
    goal = tuple((k,) * depth for k in "ABCD")
    start = ((".",) * 11, rooms)
    frontier = [(0, start)]
    best = {start: 0}
    while frontier:
        energy, (hall, rooms) = heappop(frontier)
        if rooms == goal:
            return energy
        if energy > best[hall, rooms]:
            continue
        for cost, new_hall, new_rooms in moves(hall, rooms):
            state = (new_hall, new_rooms)
            if energy + cost < best.get(state, float("inf")):
                best[state] = energy + cost
                heappush(frontier, (energy + cost, state))


# pt 1
print(least_energy(parse(diagram)))

# pt 2
unfolded = diagram[:3] + ["  #D#C#B#A#", "  #D#B#A#C#"] + diagram[3:]
print(least_energy(parse(unfolded)))
