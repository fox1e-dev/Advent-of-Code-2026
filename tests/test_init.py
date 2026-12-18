"""Tests for AoC init"""

import pytest

import advent_of_code_2026


@pytest.mark.dependency(name="parser")
@pytest.mark.parametrize("n", range(1, 5))
def test_parser(n):
    args = advent_of_code_2026.parse_args([str(n)])

    assert n == args.day


@pytest.mark.dependency(depends=["parser"])
@pytest.mark.parametrize("day", range(1, len(advent_of_code_2026.__all__) + 1))
def test_main(capsys, day):
    advent_of_code_2026.main([str(day)])

    cr = capsys.readouterr()  # collect out/err
    stdout_lines = cr.out.split("\n")
    assert stdout_lines[0].startswith(f"Running for day {day}")
    assert cr.err == ""
