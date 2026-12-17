"""Tests for Day 3 of AoC"""

import pytest

from advent_of_code_2026 import day_03


@pytest.mark.parametrize("item, expected", [("#", True), (".", False)])
def test_detect_tree(item, expected):
    output = day_03.detect_tree(item)

    assert output == expected


@pytest.mark.parametrize(
    "lines, expected",
    [
        (
            [
                "#...#",
                ".....",
                ".....",
                ".....",
                "#...#",
            ],
            1,
        ),
        (
            [
                ".#..#",
                ".....",
                ".....",
                ".#..#",
                ".....",
            ],
            1,
        ),
        (
            [
                ".....",
                ".....",
                ".##..",
                ".##..",
                ".....",
            ],
            1,
        ),
        (
            [
                "#.###",
                ".##.#",
                "##.##",
                ".#.#.",
                ".##.#",
            ],
            1,
        ),
        (
            [
                "#..#",
                ".##.",
                ".##.",
                "#..#",
            ],
            2,
        ),
        (
            [
                "#...#",
                ".....",
                "..#.#",
                ".....",
                "#.#.#",
            ],
            2,
        ),
        (
            [
                "#...#..",
                ".......",
                "..#...#",
                ".......",
                "#...#..",
                ".......",
                "..#...#",
            ],
            2,
        ),
        (
            [
                ".##..",
                ".##.#",
                ".....",
                "#.##.",
                "..##.",
            ],
            2,
        ),
        (
            [
                "#.#.#",
                ".....",
                "#.#.#",
                ".....",
                "#.#.#",
            ],
            5,
        ),
        (
            [
                "#####",
                "#####",
                "#####",
                "#####",
                "#####",
            ],
            30,
        ),
    ],
)
def test_count_trees(lines, expected):
    output = day_03.count_trees(lines)

    assert output == expected


def test_main(capsys):
    day_03.main("../src/advent_of_code_2026/in/input_03-1.txt")

    cr = capsys.readouterr()  # collect out/err
    stdout_lines = cr.out.split("\n")
    assert stdout_lines[0].startswith("Squares: ")
    # TODO: Part 2: assert stdout_lines[1].startswith("REPLACEME: ")
    assert cr.err == ""  # no `stderr` output
