from typing import cast

import part1
import part2


def test_part1():
    test_input = """
    57
    57
    55
    57
    76
    78
    57
    45
    43
    78
    43
    76
    43
    78
    57
    45
    57
    76
    43
    43
    76
        """.strip().splitlines()
    test_input = [x.strip() for x in test_input]
    test_input = cast(list[str], test_input)
    expected_output = 186276
    assert part1.solve(test_input) == expected_output


def test_part2():
    test_input = """
    57
    57
    55
    57
    76
    78
    57
    45
    43
    78
    43
    76
    43
    78
    57
    45
    57
    76
    43
    43
    76
        """.strip().splitlines()
    test_input = [x.strip() for x in test_input]
    test_input = cast(list[str], test_input)
    expected_output = 193050
    assert part2.solve(test_input) == expected_output


def test_solve_complete_input_part1():
    with open("input.txt") as f:
        input_data = f.read().strip().splitlines()
    assert part1.solve(input_data) == 208811148


def test_solve_complete_input_part2():
    with open("input.txt") as f:
        input_data = f.read().strip().splitlines()
    assert part2.solve(input_data) == 36672000
