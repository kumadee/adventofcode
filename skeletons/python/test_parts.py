from typing import cast

import part1
import part2


def test_part1():
    test_input = """
        """.strip().splitlines()
    test_input = [x.strip() for x in test_input]
    test_input = cast(list[str], test_input)
    expected_output = ""
    assert part1.solve(test_input) == expected_output


def test_part2():
    test_input = """
        """.strip().splitlines()
    test_input = [x.strip() for x in test_input]
    test_input = cast(list[str], test_input)
    expected_output = ""
    assert part2.solve(test_input) == expected_output


def test_solve_complete_input_part1():
    with open("input.txt") as f:
        input_data = f.read().strip().splitlines()
    assert part1.solve(input_data) == 0


def test_solve_complete_input_part2():
    with open("input.txt") as f:
        input_data = f.read().strip().splitlines()
    assert part2.solve(input_data) == 0
