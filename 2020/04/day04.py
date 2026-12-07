#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Solution for day 4 2020
"""

__author__ = "gmnr"
__license__ = "GPL"


import re

with open("input.txt", "r") as f:
    data = f.read()

blank = r"(?:\r?\n){2,}"
data = re.split(blank, data)

REQUIRED = ("byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid")


class Passports:
    def __init__(self, data):
        self.passports = [Document.fromString(x) for x in data]

    def complete(self):
        return sum(x.complete() for x in self.passports)

    def valids(self):
        return sum(x.valid() for x in self.passports)


class Document:
    def __init__(self, fields):
        self.fields = fields

    def complete(self):
        """Every required field is there (part 1)."""
        return all(f in self.fields for f in REQUIRED)

    def valid(self):
        """Every required field is there and passes its rule (part 2)."""
        return self.complete() and all(
            self.validateField(f, self.fields[f]) for f in REQUIRED
        )

    @staticmethod
    def validateField(field, value):
        if field == "byr":
            return value.isdigit() and 1920 <= int(value) <= 2002
        elif field == "iyr":
            return value.isdigit() and 2010 <= int(value) <= 2020
        elif field == "eyr":
            return value.isdigit() and 2020 <= int(value) <= 2030
        elif field == "hgt":
            val, dim = value[:-2], value[-2:]
            if not val.isdigit():
                return False
            if dim == "cm":
                return 150 <= int(val) <= 193
            if dim == "in":
                return 59 <= int(val) <= 76
            return False
        elif field == "hcl":
            return bool(re.fullmatch(r"#[0-9a-f]{6}", value))
        elif field == "ecl":
            return value in ["amb", "blu", "brn", "gry", "grn", "hzl", "oth"]
        elif field == "pid":
            return bool(re.fullmatch(r"\d{9}", value))

    @classmethod
    def fromString(cls, string):
        sep = r"\n+| +"
        characteristics = filter(None, re.split(sep, string))
        return cls(dict(char.split(":") for char in characteristics))


pas = Passports(data)
# pt 1
print(pas.complete())
# pt 2
print(pas.valids())
