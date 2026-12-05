"""
Advent of Code 2026, Day 4: Perilous Pier.

See: https://adventofcode.com/2026/day/4
"""

import sys
from typing import TextIO


def solve(barcode: str) -> int:

    def check(length: int) -> bool:
        buckets = [""] * length
        for i, c in enumerate(barcode):
            if c == "?":
                continue

            b = i % length
            if not buckets[b]:
                buckets[b] = c

            if buckets[b] != c:
                return False

        return True

    colors = set(barcode).difference("?")
    if not colors:
        return 1

    for l in range(len(colors), len(barcode)):
        if check(l):
            return l

    return len(barcode)


def part_one(file: TextIO) -> int:
    """
    Solve part one of the puzzle.
    """

    return sum(solve(code.strip()) for code in file)


def part_two(file: TextIO) -> int:
    """
    Solve part two of the puzzle.
    """
    return solve(file.read().replace("\n", ""))


def main():
    """
    The main entrypoint for the script.
    """
    filename = sys.argv[0].replace(".py", ".txt")

    with open(filename, encoding="utf-8") as file:
        print("Part one:", part_one(file))

    with open(filename, encoding="utf-8") as file:
        print("Part two:", part_two(file))


if __name__ == "__main__":
    main()
