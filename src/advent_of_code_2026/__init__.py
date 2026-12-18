"""Advent of Code 2026"""

import argparse
import os
import sys

from advent_of_code_2026 import day_01, day_02, day_03

__all__ = ["day_01", "day_02", "day_03"]


def parse_args(args):
    """Parse arguments

    Args:
        args: args to parse

    Returns:
        args parsed by argparse
    """
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "day",
        type=int,
        help="day to run the solution for",
    )

    return parser.parse_args(args)


def main(arg_list: list[str] | None = None):
    """Run AoC 2026 solution for given day"""

    args = parse_args(arg_list)

    print(f"Running for day {args.day}")

    dirname = os.path.dirname(__file__)

    filename = lambda day: dirname + f"/in/input_{str(day).zfill(2)}-1.txt"

    match args.day:
        case 1:
            day_01.main(filename(1))
        case 2:
            day_02.main(filename(2))
        case 3:
            day_03.main(filename(3))
        # ...
