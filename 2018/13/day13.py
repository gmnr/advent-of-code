#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day13 2018
"""

__author__ = "gmnr"
__license__ = "GPL"

from collections import defaultdict as dd, deque

with open("input.txt", "r") as f:
    data = f.read().splitlines()


class Cart:
    def __init__(self, _id, x, y, face):
        self._id = _id
        self.x = x
        self.y = y
        self.face = face
        self.dir = deque(["L", "S", "R"])

    def update_coord(self, new_coord):
        self.x, self.y = new_coord

    def __repr__(self):
        return f"{self.x},{self.y}"


def parse(data):
    tracks = dd()
    carts_pos = []
    cart_id = 1
    for y in range(len(data)):
        for x in range(len(data[y])):
            fig = data[y][x]
            if fig != " ":
                tracks[(x, y)] = fig
                if fig in "^v<>":
                    carts_pos.append(Cart(cart_id, x, y, fig))
                    cart_id += 1
                    if fig in "<>":
                        tracks[(x, y)] = "-"
                    elif fig in "v^":
                        tracks[(x, y)] = "|"
    return carts_pos, tracks


def draw(carts, tracks):
    track_pos = tracks.keys()
    max_x = max(track_pos, key=lambda x: x[0])[0]
    max_y = max(track_pos, key=lambda y: y[1])[1]
    matrix = [[" " for x in range(max_x + 1)] for y in range(max_y + 1)]
    for t_pos in track_pos:
        x, y = t_pos
        matrix[y][x] = tracks[t_pos]
    carts_dict = {(c.x, c.y): c.face for c in carts}
    cart_pos = carts_dict.keys()
    for c_pos in cart_pos:
        x, y = c_pos
        matrix[y][x] = carts_dict[c_pos]
    print("\n".join(["".join(x) for x in matrix]))


def rotate(face, d):
    lookup = {
        "vL": ">",
        "vS": "v",
        "vR": "<",
        ">L": "^",
        ">S": ">",
        ">R": "v",
        "^L": "<",
        "^S": "^",
        "^R": ">",
        "<L": "v",
        "<S": "<",
        "<R": "^",
    }
    lookup_val = face + d
    return lookup[lookup_val]


def turn(face, corner):
    lookup = {
        ">/": "^",
        ">\\": "v",
        "</": "v",
        "<\\": "^",
        "^/": ">",
        "^\\": "<",
        "v/": "<",
        "v\\": ">",
    }
    lookup_val = face + corner
    return lookup[lookup_val]


def move(cart, tracks):
    if cart.face == ">":
        new_x, new_y = cart.x + 1, cart.y
    elif cart.face == "<":
        new_x, new_y = cart.x - 1, cart.y
    elif cart.face == "^":
        new_x, new_y = cart.x, cart.y - 1
    else:
        new_x, new_y = cart.x, cart.y + 1

    new_coord = (new_x, new_y)
    rail = tracks[new_coord]
    cart.update_coord(new_coord)

    if rail in "/\\":
        cart.face = turn(cart.face, rail)
    elif rail == "+":
        d = cart.dir[0]
        cart.face = rotate(cart.face, d)
        cart.dir.rotate(-1)
    return cart


def tick(carts, tracks, crashes):
    for cart in sorted(carts, key=lambda cart: (cart.y, cart.x)):
        if cart not in carts:
            continue
        move(cart, tracks)
        for other in carts:
            if other is not cart and (other.x, other.y) == (cart.x, cart.y):
                crashes.append(cart)
                carts.remove(cart)
                carts.remove(other)
                break


carts, tracks = parse(data)
crashes = []
while len(carts) > 1:
    tick(carts, tracks, crashes)

# pt 1
print(crashes[0])

# pt 2
print(carts[0])
