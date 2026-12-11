"""
Advent of Code 2026, Day 7: Lava Flows.

See: https://adventofcode.com/2026/day/7
"""

import re
import sys
from dataclasses import dataclass
from typing import TextIO

at_coordinates = re.compile(r"""^([A-Z]+) is at (\d+),(\d+)""")
at_offset_from = re.compile(r"""^([A-Z]+) is ([\-\+]?\d+),([\-\+]?\d+) from ([A-Z]+)""")
between = re.compile(r"""^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)""")


@dataclass(frozen=True)
class Instruction:
    location: str


@dataclass(frozen=True)
class LocationAtCoordinate(Instruction):
    coordinate: complex


@dataclass(frozen=True)
class LocationAtOffset(Instruction):
    offset: complex
    relative_to: str


@dataclass(frozen=True)
class LocationBetween(Instruction):
    between: tuple[str, str]


def parse(input: str) -> Instruction:
    if m := at_coordinates.match(input):
        return LocationAtCoordinate(
            location=m.group(1),
            coordinate=complex(
                int(m.group(2)),
                int(m.group(3)),
            ),
        )
    if m := at_offset_from.match(input):
        return LocationAtOffset(
            location=m.group(1),
            offset=complex(int(m.group(2)), int(m.group(3))),
            relative_to=m.group(4),
        )
    if m := between.match(input):
        return LocationBetween(
            location=m.group(1),
            between=(m.group(2), m.group(3)),
        )
    raise ValueError("Unable to parse input: " + input)


def part_one(file: TextIO) -> complex:
    """
    Solve part one of the puzzle.
    """
    input = {}
    for line in file:
        i = parse(line)
        input[i.location] = i

    def locate(location: str) -> complex:
        i = input[location]
        if isinstance(i, LocationAtCoordinate):
            return i.coordinate
        if isinstance(i, LocationAtOffset):
            return locate(i.relative_to) + i.offset
        if isinstance(i, LocationBetween):
            a, b = locate(i.between[0]), locate(i.between[1])
            diff = b - a
            return a + diff / 2
        raise ValueError

    return locate("SHOVEL")


def part_two(file: TextIO) -> complex:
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
        print("Part two:", part_two(file))


if __name__ == "__main__":
    main()
