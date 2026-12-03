#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Helper module to calculate the execution of a script
"""

__author__ = "gmnr"
__license__ = "GPL"

import time
import sys

_start = time.perf_counter()


def calculate_performance():
    """Calculate LOC of the running script and time elapsed since module import"""

    elapsed = time.perf_counter() - _start
    path = sys.modules["__main__"].__file__
    path = path if path else False

    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()

    loc = sum(1 for l in lines if l.strip() and not l.strip().startswith("#"))
    return loc, lines, elapsed


def report():
    """Pretty print the result"""
    loc, lines, elapsed = calculate_performance()
    perf_string = f" LOC: {loc - 2} ({len(lines)} total)  time: {elapsed:.4f}s "
    print("-" * len(perf_string))
    print(perf_string)
