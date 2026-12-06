#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day21 2015
"""

__author__ = "gmnr"
__license__ = "GPL"


with open("input.txt", "r") as f:
    data = f.read()

import re
from collections import defaultdict as dd
from itertools import combinations

regex = r"\d+"
boss_stats = re.findall(regex, data)

items = """Weapons Dagger 8 4 0
Weapons Shortsword 10 5 0
Weapons Warhammer 25 6 0
Weapons Longsword 40 7 0
Weapons Greataxe 74 8 0
Armor Leather 13 0 1
Armor Chainmail 31 0 2
Armor Splintmail 53 0 3
Armor Bandedmail 75 0 4
Armor Platemail 102 0 5
Rings Damage+1 25 1 0
Rings Damage+2 50 2 0
Rings Damage+3 100 3 0
Rings Defense+1 20 0 1
Rings Defense+2 40 0 2
Rings Defense+3 80 0 3"""


class Warrior:
    def __init__(self, hlt, dmg, arm):
        self.hlt = int(hlt)
        self.dmg = int(dmg)
        self.arm = int(arm)

    def equip(self, items):
        for item in items:
            if item == None:
                continue
            self.dmg += item.dmg
            self.arm += item.arm

    def __repr__(self):
        return f"Hit Points: {self.hlt}\nDamage: {self.dmg}\nArmor: {self.arm}"


class Item:
    def __init__(self, name, cost, dmg, arm):
        self.name = name
        self.cost = int(cost)
        self.dmg = int(dmg)
        self.arm = int(arm)

    def __repr__(self):
        return f"{self.name}"


class Shop:
    def __init__(self, data):
        self.items = self.init(data)

    def init(self, items):
        kind = dd(list)
        for item in items.splitlines():
            _type, *rest = item.split()
            kind[_type].append(Item(*rest))
        return kind

    def get_price(self, items):
        return sum(x.cost for x in items if x != None)

    def shopping(self):
        """Every legal loadout: exactly 1 weapon, 0-1 armor, 0-2 different rings."""
        rings = self.items["Rings"]
        ring_sets = [()] + [(r,) for r in rings] + list(combinations(rings, 2))
        for weapon in self.items["Weapons"]:
            for armor in self.items["Armor"] + [None]:
                for ring_set in ring_sets:
                    comb = (weapon, armor, *ring_set)
                    yield (comb, self.get_price(comb))


def win(me, other):
    while me.hlt > 0:
        other.hlt -= max(1, me.dmg - other.arm)
        if other.hlt <= 0:
            return True
        me.hlt -= max(1, other.dmg - me.arm)
    return False


shop = Shop(items)
cheapest_win = float("inf")
priciest_loss = 0
for gear, price in shop.shopping():
    me = Warrior(100, 0, 0)
    me.equip(gear)
    if win(me, Warrior(*boss_stats)):
        cheapest_win = min(cheapest_win, price)
    else:
        priciest_loss = max(priciest_loss, price)

# pt 1
print(cheapest_win)
# pt 2
print(priciest_loss)
