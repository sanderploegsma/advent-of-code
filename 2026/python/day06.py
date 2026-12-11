"""
Advent of Code 2026, Day 6: Obscured Airfield.

See: https://adventofcode.com/2026/day/6
"""

import sys
from collections import defaultdict
from typing import TextIO


def parse(input: TextIO) -> dict[int, set[int]]:
    connections = defaultdict(set)
    for line in input:
        source, targets = line.split("-")
        for target in targets.split(","):
            connections[int(source)].add(int(target))
            connections[int(target)].add(int(source))

    return dict(connections)


def distances(connections: dict[int, set[int]], to: int) -> dict[int, int]:
    result = {to: 0}
    queue = [to]
    while queue:
        a = queue.pop(0)
        for b in connections[a]:
            if b not in result:
                result[b] = result[a] + 1
                queue.append(b)

    return result


def part_one(file: TextIO) -> int:
    """
    Solve part one of the puzzle.
    """
    connections = parse(file)
    corners = [id for id, neighbours in connections.items() if len(neighbours) == 2]
    corner_distances = defaultdict(set)
    for c in corners:
        for id, d in distances(connections, to=c).items():
            corner_distances[id].add(d)

    return next(id for id, dists in corner_distances.items() if len(dists) == 1)


def part_two(file: TextIO, coordinates: tuple[complex, complex, complex]) -> complex:
    """
    Solve part two of the puzzle.
    """
    raise NotImplementedError


def main():
    """
    The main entrypoint for the script.
    """
    filename = sys.argv[0].replace(".py", ".txt")

    with open(filename, encoding="utf-8") as file:
        print("Part one:", part_one(file))

    with open(filename, encoding="utf-8") as file:
        print("Part two:", part_two(file, (47 + 30j, 29 + 59j, 56 + 35j)))


if __name__ == "__main__":
    main()
