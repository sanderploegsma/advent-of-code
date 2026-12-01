"""
Advent of Code 2026, Day 1: Dusty Shed.

See: https://adventofcode.com/2026/day/1
"""

import sys
from collections import Counter
from typing import TextIO


def part_one(file: TextIO) -> int:
    """
    Solve part one of the puzzle.
    """
    counter = Counter(file)
    a, b, c = [int(x) for x, _ in counter.most_common(3)]
    return a * b * c


def part_two(file: TextIO) -> int:
    """
    Solve part two of the puzzle.
    """
    counter = Counter(file)
    a, b, c = [int(x) for x, _ in counter.most_common()[-3:]]
    return a * b * c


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
