"""Advent of Code 2026"""

import argparse
import os

from advent_of_code_2026 import day_01, day_02, day_03


def main():
    """Run AoC 2026 solution for given day"""

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "day",
        type=int,
        help="day to run the solution for",
    )

    args = parser.parse_args()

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
