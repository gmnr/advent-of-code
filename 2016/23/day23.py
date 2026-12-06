#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day23 2016
"""

__author__ = "gmnr"
__license__ = "GPL"


import utilities.advent as aoc

TOGGLE = {"inc": "dec", "dec": "inc", "tgl": "inc", "jnz": "cpy", "cpy": "jnz"}


def parse(data):
    """Each line as a list [op, *args], numbers already converted."""
    return [
        [int(a) if a.lstrip("-").isdigit() else a for a in line.split()]
        for line in data
    ]


def shortcut(prog, ip, regs):
    """If a known loop starts at `ip`, do its work at once and return the
    next instruction; otherwise None. Checked on the live program, since
    `tgl` can rewrite it while it runs."""
    val = lambda v: v if isinstance(v, int) else regs[v]
    w = prog[ip : ip + 6]
    ops = [i[0] for i in w]

    # cpy X c / inc a / dec c / jnz c -2 / dec d / jnz d -5  ->  a += X * d
    if ops == ["cpy", "inc", "dec", "jnz", "dec", "jnz"]:
        x, c = w[0][1:]
        a, d = w[1][1], w[4][1]
        if (
            w[2][1] == w[3][1] == c
            and w[5][1] == d
            and (w[3][2], w[5][2]) == (-2, -5)
            and val(x) > 0
            and regs[d] > 0
        ):
            regs[a] += val(x) * regs[d]
            regs[c] = regs[d] = 0
            return ip + 6

    # inc x / dec y / jnz y -2, in either order  ->  x += y
    if len(w) >= 3 and w[2][0] == "jnz" and w[2][2] == -2:
        pair = {w[0][0]: w[0][1], w[1][0]: w[1][1]}
        if set(pair) == {"inc", "dec"} and w[2][1] == pair["dec"]:
            x, y = pair["inc"], pair["dec"]
            if regs[y] > 0:
                regs[x] += regs[y]
                regs[y] = 0
                return ip + 3
    return None


def run(prog, a):
    prog = [list(i) for i in prog]  # tgl rewrites it: work on a copy
    regs = {"a": a, "b": 0, "c": 0, "d": 0}
    val = lambda v: v if isinstance(v, int) else regs[v]
    ip = 0
    while 0 <= ip < len(prog):
        nxt = shortcut(prog, ip, regs)
        if nxt is not None:
            ip = nxt
            continue

        op, *args = prog[ip]
        if op == "cpy" and isinstance(args[1], str):  # skip invalid cpy X 2
            regs[args[1]] = val(args[0])
        elif op == "inc":
            regs[args[0]] += 1
        elif op == "dec":
            regs[args[0]] -= 1
        elif op == "jnz" and val(args[0]) != 0:
            ip += val(args[1])
            continue
        elif op == "tgl":
            target = ip + val(args[0])
            if 0 <= target < len(prog):
                prog[target][0] = TOGGLE[prog[target][0]]
        ip += 1
    return regs["a"]


prog = parse(aoc.read_input())

# pt 1
print(run(prog, 7))

# pt 2
print(run(prog, 12))
