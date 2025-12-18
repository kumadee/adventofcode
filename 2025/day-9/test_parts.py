import part1
import part2

from typing import List, cast

import pytest


def test_part1():
    test_input = """
7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3
        """.strip().splitlines()
    test_input = cast(List[str], test_input)
    expected_output = 50
    assert part1.solve(test_input) == expected_output


@pytest.mark.skip(reason="not implemented yet")
def test_part2():
    test_input = """
        """.strip().splitlines()
    test_input = cast(List[str], test_input)
    expected_output = 0
    assert part2.solve(test_input) == expected_output


def test_complete_part1():
    with open("input.txt") as f:
        input_data = f.readlines()
    expected_output = 4741451444
    assert part1.solve(input_data) == expected_output


@pytest.mark.skip(reason="not implemented yet")
def test_complete_part2():
    with open("input.txt") as f:
        input_data = f.readlines()
    expected_output = 0
    assert part2.solve(input_data) == expected_output
