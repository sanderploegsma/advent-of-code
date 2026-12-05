"""
Advent of Code 2026, Day 3: Foggy Forest.

See: https://adventofcode.com/2026/day/3
"""

import io

import pytest

from day03 import part_one, part_two


@pytest.mark.parametrize(
    ("input", "expected"),
    [
        ("#...#\n.....\n.....\n.....\n#...#", 1),
        (".#..#\n.....\n.....\n.#..#\n.....", 1),
        (".....\n.....\n.##..\n.##..\n.....", 1),
        ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 1),
        ("#..#\n.##.\n.##.\n#..#", 2),
        ("#...#\n.....\n..#.#\n.....\n#.#.#", 2),
        ("#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#", 2),
        (".##..\n.##.#\n.....\n#.##.\n..##.", 2),
        ("#.#.#\n.....\n#.#.#\n.....\n#.#.#", 5),
        ("#####\n#####\n#####\n#####\n#####", 30),
    ],
)
def test_part_one(input: str, expected: int) -> None:
    """
    Test that checks if the solution for part one works on the example input.
    """
    assert part_one(io.StringIO(input)) == expected


@pytest.mark.parametrize(
    ("input", "expected"),
    [
        ("#...#\n.....\n.....\n.....\n#...#", 1),
        (".#...\n....#\n.....\n#....\n...#.", 1),
        ("..#..\n.....\n#...#\n.....\n..#..", 1),
        ("....#..\n.......\n#......\n.......\n......#\n.......\n..#....", 1),
        ("#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#", 6),
        ("..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..", 6),
        ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 5),
        ("#######\n#######\n#######\n#######\n#######\n#######\n#######", 196),
    ],
)
def test_part_two(input: str, expected: int) -> None:
    """
    Test that checks if the solution for part two works on the example input.
    """
    assert part_two(io.StringIO(input)) == expected
