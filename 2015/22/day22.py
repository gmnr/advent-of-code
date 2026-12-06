#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day22 2015
"""

__author__ = "gmnr"
__license__ = "GPL"


import re
from heapq import heappop, heappush

with open("input.txt", "r") as f:
    data = f.read()

boss_hp, boss_dmg = (int(x) for x in re.findall(r"\d+", data))

SPELLS = {
    "Magic Missile": (53, 4, 0, None, 0),
    "Drain": (73, 2, 2, None, 0),
    "Shield": (113, 0, 0, 0, 6),
    "Poison": (173, 0, 0, 1, 6),
    "Recharge": (229, 0, 0, 2, 5),
}


def tick(boss, mana, timers):
    shield, poison, recharge = timers
    armor = 7 if shield else 0
    if poison:
        boss -= 3
    if recharge:
        mana += 101
    return boss, mana, armor, tuple(max(0, t - 1) for t in timers)


def least_mana(hard=False):
    start = (0, 50, 500, boss_hp, (0, 0, 0))
    frontier = [start]
    seen = set()
    while frontier:
        spent, hp, mana, boss, timers = heappop(frontier)
        if (hp, mana, boss, timers) in seen:
            continue
        seen.add((hp, mana, boss, timers))
        if boss <= 0:
            return spent

        # player turn
        if hard:
            hp -= 1
            if hp <= 0:
                continue
        boss, mana, _, timers = tick(boss, mana, timers)
        if boss <= 0:
            return spent

        for cost, dmg, heal, effect, turns in SPELLS.values():
            # can't afford it, or its effect is still running
            if cost > mana or (effect is not None and timers[effect]):
                continue
            new_timers = list(timers)
            if effect is not None:
                new_timers[effect] = turns
            b = boss - dmg
            h = hp + heal
            m = mana - cost
            if b <= 0:
                heappush(frontier, (spent + cost, h, m, b, tuple(new_timers)))
                continue

            # boss turn
            b, m, armor, t = tick(b, m, tuple(new_timers))
            if b <= 0:
                heappush(frontier, (spent + cost, h, m, b, t))
                continue
            h -= max(1, boss_dmg - armor)
            if h > 0:
                heappush(frontier, (spent + cost, h, m, b, t))
    return None


# pt1
print(least_mana())

# pt2
print(least_mana(hard=True))
