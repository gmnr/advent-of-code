#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day14 2016
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import advent as aoc
from hashlib import md5
import re

salt = aoc.read_input()[0]

THREE = re.compile(r"(.)\1\1")
FIVE = re.compile(r"(.)\1{4}")


def plain_hash(i):
    return md5(f"{salt}{i}".encode()).hexdigest()


def stretch_hash(i):
    h = md5(f"{salt}{i}".encode()).hexdigest().encode()
    for _ in range(2016):
        h = md5(h).hexdigest().encode()
    return h.decode()


def index_of_64th_key(hash_fn):
    """Hash every index once; remember its first triple and its runs of five."""
    triples, fives = [], []
    keys = i = 0
    while True:
        # make sure the hashes up to i + 1000 are known
        while len(triples) <= i + 1000:
            h = hash_fn(len(triples))
            t = THREE.search(h)
            triples.append(t.group(1) if t else None)
            fives.append(set(FIVE.findall(h)))
        c = triples[i]
        if c and any(c in fives[j] for j in range(i + 1, i + 1001)):
            keys += 1
            if keys == 64:
                return i
        i += 1


# pt 1
print(index_of_64th_key(plain_hash))

# pt 2
print(index_of_64th_key(stretch_hash))
