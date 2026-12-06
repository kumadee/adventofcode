import part1
import part2
import pytest
import testhelper


def test_part1():
    test_input = testhelper.small_input_data()
    expected_output = "6"
    assert part1.solve(test_input) == expected_output


def test_part2():
    test_input = testhelper.small_input_data()
    expected_output = "12,22"
    known_positions = {
        "1": (11, 20),
        "2": (10, 22),
        "3": (12, 20),
    }
    assert part2.solve(test_input, "7", known_positions) == expected_output


def test_solve_complete_input_part1():
    input_data = testhelper.read_input_file()
    assert part1.solve(input_data) == "1676"


@pytest.mark.skip(reason="Not yet implemented")
def test_solve_complete_input_part2():
    input_data = testhelper.read_input_file()

    known_positions = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }
    assert part2.solve(input_data, "2026", known_positions) == ""
