import part1
import part2
import pytest
import testhelper


@pytest.mark.parametrize(
    ("program", "expected_output"),
    (
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ),
)
def test_part1(program: str, expected_output: int):
    assert part1.solve(program) == expected_output


@pytest.mark.parametrize(
    ("program", "expected_output"),
    (
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ),
)
def test_part2(program: str, expected_output: int):
    assert part2.solve(program)[0] == expected_output


def test_solve_complete_input_part1():
    input_data = testhelper.read_input_file()
    assert part1.solve(input_data) == 3400


def test_solve_complete_input_part2():
    input_data = testhelper.read_input_file()
    assert part2.solve(input_data)[0] == 5599
