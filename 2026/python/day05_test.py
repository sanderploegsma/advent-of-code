"""
Advent of Code 2026, Day 5: Rhythmic Factory.

See: https://adventofcode.com/2026/day/5
"""

import io

import pytest

from day05 import part_one, part_two

EXAMPLE = """\
[9] [*9] [/2] [1->9] [oct] [bksp]
"""


@pytest.fixture()
def example() -> str:
    return EXAMPLE


def test_part_one(example: str) -> None:
    """
    Test that checks if the solution for part one works on the example input.
    """
    assert part_one(io.StringIO(example)) == 4268


def test_part_two(example: str) -> None:
    """
    Test that checks if the solution for part two works on the example input.
    """
    assert part_two(io.StringIO(example)) == 35332647
