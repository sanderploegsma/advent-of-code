"""
Advent of Code 2026, Day 8: Word Pass.

See: https://adventofcode.com/2026/day/8
"""

import pytest

from day08 import part_one, part_two


@pytest.fixture()
def example() -> dict:
    return {"seed": "abcde", "start": 60, "length": 8}


def test_part_one(example: dict) -> None:
    """
    Test that checks if the solution for part one works on the example input.
    """
    assert part_one(**example) == "dceacbed"


def test_part_two(example: dict) -> None:
    """
    Test that checks if the solution for part two works on the example input.
    """
    assert part_two(**example) == "edebcaac"
