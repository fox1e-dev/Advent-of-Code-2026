"""Tests for Day 2 of AoC"""

import os

import pytest

from advent_of_code_2026 import day_02

# roygbv


@pytest.mark.dependency(name="increment")
@pytest.mark.parametrize(
    "last_wp,next_wp,expected",
    [
        ("r", "r", 6),
        ("r", "o", 1),
        ("b", "g", 5),
        ("g", "v", 2),
        ("v", "y", 3),
    ],
)
def test_increment(next_wp, last_wp, expected):
    output = day_02.increment(next_wp, last_wp)

    assert expected == output


@pytest.mark.dependency(name="follow_program", depends=["increment"])
@pytest.mark.parametrize(
    "program,expected", [("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)]
)
def test_follow_program(program, expected):
    output = day_02.follow_program(program)

    assert expected == output


@pytest.mark.dependency(name="rearrange", depends=["increment"])
@pytest.mark.parametrize(
    "program,expected",
    [
        ("rybryb", "rrbbyy"),
        ("vrvbvg", "rvvvbg"),
    ],
)
def test_rearrange(program, expected):
    output = day_02.rearrange(program)

    assert expected == output


@pytest.mark.dependency(name="rearrange_dist", depends=["rearrange", "follow_program"])
@pytest.mark.parametrize(
    "program,expected",
    [("rybryb", 32), ("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)],
)
def test_rearrange_dist(program, expected):
    program = day_02.rearrange(program)

    output = day_02.follow_program(program)

    assert expected == output


@pytest.mark.dependency(depends=["rearrange", "follow_program", "rearrange_dist"])
def test_main(capsys):
    day_02.main(
        os.path.dirname(__file__) + "/../src/advent_of_code_2026/in/input_02-1.txt"
    )

    cr = capsys.readouterr()  # collect out/err
    stdout_lines = cr.out.split("\n")
    assert stdout_lines[0].startswith("Distance travelled: ")
    assert stdout_lines[1].startswith("Distance travelled rearranged: ")
    assert cr.err == ""  # no `stderr` output
