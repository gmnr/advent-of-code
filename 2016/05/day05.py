#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day05 2016
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import advent as aoc
from hashlib import md5
from itertools import count

data = aoc.read_input()[0]


def find_passwords(door):
    """Both passwords in one scan over the hashes that start with 00000."""
    base = md5(door.encode())
    first, second = "", [None] * 8
    for i in count():
        h = base.copy()
        h.update(str(i).encode())
        d = h.digest()
        if d[0] or d[1] or d[2] > 0x0F:
            continue
        sixth, seventh = d[2], d[3] >> 4
        if len(first) < 8:
            first += f"{sixth:x}"
        if sixth < 8 and second[sixth] is None:
            second[sixth] = f"{seventh:x}"
        if len(first) == 8 and None not in second:
            return first, "".join(second)


pwd1, pwd2 = find_passwords(data)

# pt 1
print(pwd1)

# pt 2
print(pwd2)
