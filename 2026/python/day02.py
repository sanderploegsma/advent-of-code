"""
Advent of Code 2026, Day 2: Fulminating Farmland.

See: https://adventofcode.com/2026/day/2
"""

import sys
from collections import Counter, defaultdict

colors = ["r", "o", "y", "g", "b", "v"]


def distances():
    result: dict[str, dict[str, int]] = defaultdict(dict)
    for i, c1 in enumerate(colors):
        _colors = [*colors[i + 1 :], *colors[:i], c1]
        for d, c2 in reversed(list(enumerate(_colors, start=1))):
            result[c1][c2] = d

    return dict(result)


def part_one(input: str) -> int:
    """
    Solve part one of the puzzle.
    """
    position = colors[0]
    d = distances()
    steps = 0
    for target in input:
        steps += d[position][target]
        position = target
    return steps


def part_two(input: str) -> int:
    """
    Solve part two of the puzzle.
    """
    instructions = dict(Counter(input))
    all_dist = distances()
    steps = 0
    position = colors[0]
    while instructions:
        position, dist = next(
            (t, d)
            for t, d in all_dist[position].items()
            if t in instructions and instructions[t] > 0
        )
        steps += dist
        instructions[position] -= 1
        if instructions[position] == 0:
            del instructions[position]
    return steps


def main():
    """
    The main entrypoint for the script.
    """
    filename = sys.argv[0].replace(".py", ".txt")

    with open(filename, encoding="utf-8") as file:
        print("Part one:", part_one(file.read().strip()))

    with open(filename, encoding="utf-8") as file:
        print("Part two:", part_two(file.read().strip()))


if __name__ == "__main__":
    main()
