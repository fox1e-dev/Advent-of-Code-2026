"""Tests for Day 1 of AoC"""

import os

import pytest

from advent_of_code_2026 import day_01

num_in = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]


@pytest.mark.dependency
def test_three_most_common():
    expected = {43, 57, 76}

    output = day_01.most_common(num_in, 3)

    assert expected == output


@pytest.mark.dependency
def test_three_least_common():
    expected = {45, 55, 78}

    output = day_01.least_common(num_in, 3)

    assert expected == output


@pytest.mark.dependency
def test_product_of_set():
    nums = {43, 57, 76}

    assert day_01.product_of_set(nums) == 186276


@pytest.mark.dependency(
    depends=["test_three_most_common", "test_three_least_common", "test_product_of_set"]
)
def test_main(capsys):
    day_01.main(
        os.path.dirname(__file__) + "/../src/advent_of_code_2026/in/input_01-1.txt"
    )

    cr = capsys.readouterr()  # collect out/err
    stdout_lines = cr.out.split("\n")
    assert stdout_lines[0].startswith("Three most common product: ")
    assert stdout_lines[1].startswith("Three least common product: ")
    assert cr.err == ""  # no `stderr` output
