"""
Advent of Code 2026, Day 3: Foggy Forest.

See: https://adventofcode.com/2026/day/3
"""

import sys
from typing import TextIO

from grid import Grid


def part_one(file: TextIO) -> int:
    """
    Solve part one of the puzzle.
    """
    grid = Grid.from_ascii_grid(file.read(), ignore_chars=".")
    squares = 0
    for a in grid:
        for i in range(1, grid.width - int(a.real)):
            if all(
                (a + dxy) in grid
                for dxy in [complex(i, 0), complex(0, i), complex(i, i)]
            ):
                squares += 1
    return squares


def part_two(file: TextIO) -> int:
    """
    Solve part two of the puzzle.
    """
    grid = Grid.from_ascii_grid(file.read(), ignore_chars=".")
    squares = set[frozenset[complex]]()
    for a in grid:
        for b in grid:
            if a == b:
                continue
            dxy = b - a
            c = a + dxy * 1j
            d = a + dxy + dxy * 1j
            if c in grid and d in grid:
                squares.add(frozenset((a, b, c, d)))
    return len(squares)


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
