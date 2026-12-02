"""
Advent of Code 2026, Day 2: Fulminating Farmland.

See: https://adventofcode.com/2026/day/2
"""

import pytest

from day02 import part_one, part_two


@pytest.mark.parametrize(
    ("example", "expected"),
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_part_one(example: str, expected: int) -> None:
    """
    Test that checks if the solution for part one works on the example input.
    """
    assert part_one(example) == expected


@pytest.mark.parametrize(
    ("example", "expected"),
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_part_two(example: str, expected: int) -> None:
    """
    Test that checks if the solution for part two works on the example input.
    """
    assert part_two(example) == expected
