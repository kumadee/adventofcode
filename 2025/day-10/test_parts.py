from typing import cast

import part1
import part2
import pytest


def test_part1():
    test_input = """
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
        """.strip().splitlines()
    test_input = cast(list[str], test_input)
    expected_output = 7
    assert part1.solve(test_input) == expected_output


@pytest.mark.skip(reason="not implemented yet")
def test_part2():
    test_input = """
        """.strip().splitlines()
    test_input = cast(list[str], test_input)
    expected_output = 0
    assert part2.solve(test_input) == expected_output


@pytest.mark.skip(reason="not implemented yet")
def test_complete_part1():
    with open("input.txt") as f:
        input_data = f.readlines()
    expected_output = 7
    assert part1.solve(input_data) == expected_output


@pytest.mark.skip(reason="not implemented yet")
def test_complete_part2():
    with open("input.txt") as f:
        input_data = f.readlines()
    expected_output = 0
    assert part2.solve(input_data) == expected_output
