"""
Advent of Code 2026, Day 5: Rhythmic Factory.

See: https://adventofcode.com/2026/day/5
"""

import sys
from collections.abc import Callable
from functools import partial
from typing import TextIO

Button = Callable[[int], int]


def append(value: int, n: int):
    return 10 * value + n


def multiply(value: int, n: int):
    return value * n


def divide(value: int, n: int):
    return value // n


def replace(value: int, target: int, replacement: int):
    return int(str(value).replace(str(target), str(replacement)))


def oct(value: int):
    return int(f"{value:o}")


def parse(button: str) -> Button:
    action = button.strip("[]")

    if action == "oct":
        return oct

    if action == "bksp":
        return partial(divide, n=10)

    if action[0] == "*":
        return partial(multiply, n=int(action[1:]))

    if action[0] == "/":
        return partial(divide, n=int(action[1:]))

    if "->" in action:
        a, b = action.split("->", maxsplit=1)
        return partial(replace, target=int(a), replacement=int(b))

    return partial(append, n=int(action))


def parse_buttons(buttons: str):
    return [parse(button) for button in buttons.split(" ")]


def part_one(file: TextIO) -> int:
    """
    Solve part one of the puzzle.
    """
    buttons = parse_buttons(file.read().strip())
    values = {0}
    for _ in range(3):
        for n in values.copy():
            for button in buttons:
                values.add(button(n))

    return sum(values)


def part_two(file: TextIO) -> int:
    """
    Solve part two of the puzzle.
    """
    buttons = parse_buttons(file.read().strip())
    values = {0}
    previous_size = 0
    while previous_size < len(values):
        previous_size = len(values)
        for n in values.copy():
            for button in buttons:
                value = button(n)
                if value < 10_000:
                    values.add(value)

    return sum(values)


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
