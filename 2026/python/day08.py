"""
Advent of Code 2026, Day 8: Word Pass.

See: https://adventofcode.com/2026/day/8
"""


def part_one(seed: str, start: int, length: int) -> str:
    """
    Solve part one of the puzzle.
    """
    expanded, n = seed, 1
    while len(expanded) <= start + length:
        letters = expanded[n - 1 : n - 1 + n]
        expanded += letters[::-1]
        n += 1

    return expanded[start - 1 : start - 1 + length]


def part_two(seed: str, start: int, length: int) -> str:
    """
    Solve part two of the puzzle.
    """
    raise NotImplementedError


def main():
    """
    The main entrypoint for the script.
    """
    input = {"seed": "bvprqkfh", "start": 1316, "length": 16}
    print("Part one:", part_one(**input))
    print("Part two:", part_two(**input))


if __name__ == "__main__":
    main()
