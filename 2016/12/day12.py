#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day12 2016
"""

__author__ = "gmnr"
__license__ = "GPL"


from utilities import advent as aoc

data = aoc.read_input()


def compile_program(data):
    """Parse once into tuples; turn `inc x / dec y / jnz y -2` into an `add`."""
    prog = [
        tuple(int(a) if a.lstrip("-").isdigit() else a for a in line.split())
        for line in data
    ]
    for i in range(len(prog) - 2):
        a, b, c = prog[i : i + 3]
        if (a[0], b[0], c[0]) == ("inc", "dec", "jnz") and c[1:] == (b[1], -2):
            # x += y; y = 0, then fall through the (now no-op) jnz
            prog[i] = ("add", a[1], b[1])
            prog[i + 1] = ("cpy", 0, b[1])
            prog[i + 2] = ("jnz", 0, 0)
    return prog


def run(prog, c=0):
    regs = {"a": 0, "b": 0, "c": c, "d": 0}
    val = lambda v: v if isinstance(v, int) else regs[v]
    ip = 0
    while ip < len(prog):
        op, *args = prog[ip]
        if op == "cpy":
            regs[args[1]] = val(args[0])
        elif op == "inc":
            regs[args[0]] += 1
        elif op == "dec":
            regs[args[0]] -= 1
        elif op == "add":
            regs[args[0]] += regs[args[1]]
        elif op == "jnz" and val(args[0]) != 0:
            ip += val(args[1])
            continue
        ip += 1
    return regs["a"]


prog = compile_program(data)

# pt 1
print(run(prog))

# pt 2
print(run(prog, c=1))
