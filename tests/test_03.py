"""Tests for Day 3 of AoC"""

import os

import pytest

from advent_of_code_2026 import day_03


class TestPart1:
    @pytest.mark.dependency(name="detect_tree")
    @pytest.mark.parametrize("item, expected", [("#", True), (".", False)])
    def test_detect_tree(self, item, expected):
        output = day_03.detect_tree(item)

        assert output == expected

    @pytest.mark.dependency(name="count_squares", depends=["detect_tree"])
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
    def test_count_squares(self, lines, expected):
        tree_map = [list(map(day_03.detect_tree, line.strip())) for line in lines]

        output = day_03.count_tree_squares(tree_map)

        assert output == expected


class TestPart2:
    @pytest.mark.dependency(name="get_whole_square")
    @pytest.mark.parametrize(
        "points_in, expected",
        [
            (((0, 0), (4, 0)), day_03.Square((0, 0), (4, 0), (4, 4), (0, 4))),
            (((1, 0), (4, 1)), day_03.Square((1, 0), (4, 1), (3, 4), (0, 3))),
            (((2, 0), (0, 2)), day_03.Square((2, 0), (0, 2), (2, 4), (4, 2))),
            (((3, 0), (0, 1)), day_03.Square((3, 0), (0, 1), (1, 4), (4, 3))),
            (((4, 0), (0, 2)), day_03.Square((4, 0), (0, 2), (2, 6), (6, 4))),
        ],
    )
    def test_get_whole_square(self, points_in, expected):
        output = day_03.get_whole_square(*points_in)

        assert output == expected

    @pytest.mark.dependency(
        name="rotated_squares_increment", depends=["get_whole_square", "detect_tree"]
    )
    @pytest.mark.parametrize(
        "point_a, point_b, squares, lines, expected",
        [
            (
                (0, 0),
                (4, 0),
                0,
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
                (1, 0),
                (4, 1),
                0,
                [
                    ".#...",
                    "....#",
                    ".....",
                    "#....",
                    "...#.",
                ],
                1,
            ),
            (
                (2, 0),
                (0, 2),
                0,
                [
                    "..#..",
                    ".....",
                    "#...#",
                    ".....",
                    "..#..",
                ],
                1,
            ),
            (
                (4, 0),
                (0, 2),
                0,
                [
                    "....#..",
                    ".......",
                    "#......",
                    ".......",
                    "......#",
                    ".......",
                    "..#....",
                ],
                1,
            ),
            (
                (4, 0),
                (6, 4),
                1,
                [
                    "....#..",
                    ".......",
                    "#......",
                    ".......",
                    "......#",
                    ".......",
                    "..#....",
                ],
                1,
            ),
            (
                (4, 0),
                (0, 4),
                1,
                [
                    "....#..",
                    ".......",
                    "#......",
                    ".......",
                    "......#",
                    ".......",
                    "..#....",
                ],
                1,
            ),
            (
                (0, 0),
                (3, 0),
                5,
                [
                    "#..#..#",
                    ".......",
                    ".......",
                    "#..#..#",
                    ".......",
                    ".......",
                    "#..#..#",
                ],
                6,
            ),
            # (
            #     (3, 3),
            #     (0, 4),
            #     5,
            #     [
            #         "..#....",
            #         "....#..",
            #         ".#....#",
            #         "...#...",
            #         "#....#.",
            #         "..#....",
            #         "....#..",
            #     ],
            #     6,
            # ),
            (
                (3, 0),
                (2, 1),
                2,
                [
                    "#.###",
                    ".##.#",
                    "##.##",
                    ".#.#.",
                    ".##.#",
                ],
                3,
            ),
            (
                (0, 0),
                (1, 0),
                122,
                [
                    "#######",
                    "#######",
                    "#######",
                    "#######",
                    "#######",
                    "#######",
                    "#######",
                ],
                123,
            ),
        ],
    )
    def test_rotated_squares_increment(
        self, point_a, point_b, squares, lines, expected
    ):
        tree_map = [list(map(day_03.detect_tree, line.strip())) for line in lines]

        output = day_03.rotated_squares_increment(point_a, point_b, squares, tree_map)

        assert output == expected

    @pytest.mark.dependency(
        name="count_rotated_tree_squares",
        depends=["detect_tree", "rotated_squares_increment"],
    )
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
                    ".#...",
                    "....#",
                    ".....",
                    "#....",
                    "...#.",
                ],
                1,
            ),
            (
                [
                    "..#..",
                    ".....",
                    "#...#",
                    ".....",
                    "..#..",
                ],
                1,
            ),
            (
                [
                    "....#..",
                    ".......",
                    "#......",
                    ".......",
                    "......#",
                    ".......",
                    "..#....",
                ],
                1,
            ),
            (
                [
                    "#..#..#",
                    ".......",
                    ".......",
                    "#..#..#",
                    ".......",
                    ".......",
                    "#..#..#",
                ],
                6,
            ),
            (
                [
                    "..#....",
                    "....#..",
                    ".#....#",
                    "...#...",
                    "#....#.",
                    "..#....",
                    "....#..",
                ],
                6,
            ),
            (
                [
                    "#.###",
                    ".##.#",
                    "##.##",
                    ".#.#.",
                    ".##.#",
                ],
                5,
            ),
            (
                [
                    "#######",
                    "#######",
                    "#######",
                    "#######",
                    "#######",
                    "#######",
                    "#######",
                ],
                196,
            ),
        ],
    )
    def test_count_rotated_tree_squares(self, lines, expected):
        tree_map = [list(map(day_03.detect_tree, line.strip())) for line in lines]

        output = day_03.count_rotated_tree_squares(tree_map)

        assert output == expected


@pytest.mark.dependency(depends=["count_squares", "count_rotated_tree_squares"])
def test_main(capsys):
    day_03.main(
        os.path.dirname(__file__) + "/../src/advent_of_code_2026/in/input_03-1.txt"
    )

    cr = capsys.readouterr()  # collect out/err
    stdout_lines = cr.out.split("\n")
    assert stdout_lines[0].startswith("Squares: ")
    assert stdout_lines[1].startswith("Rotated squares: ")
    assert cr.err == ""  # no `stderr` output
