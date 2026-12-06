"""
Advent of Code 2026, Day 6: Obscured Airfield.

See: https://adventofcode.com/2026/day/6
"""

import io

import pytest

from day06 import part_one, part_two

EXAMPLE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


@pytest.fixture()
def example() -> str:
    return EXAMPLE


def test_part_one(example: str) -> None:
    """
    Test that checks if the solution for part one works on the example input.
    """
    assert part_one(io.StringIO(example)) == 6


def test_part_two(example: str) -> None:
    """
    Test that checks if the solution for part two works on the example input.
    """
    assert part_two(io.StringIO(example), (11 + 20j, 10 + 22j, 12 + 20j)) == 12 + 22j
