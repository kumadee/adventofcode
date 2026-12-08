import part1
import part2
import pytest
import testhelper


def test_part1():
    test_input = testhelper.small_input_data()
    expected_output = "dceacbed"
    assert part1.solve(test_input) == expected_output


@pytest.mark.skip(reason="Not yet implemented")
def test_part2():
    test_input = testhelper.small_input_data()
    expected_output = "edebcaac"
    assert part2.solve(test_input) == expected_output


def test_solve_complete_input_part1():
    input_data = testhelper.read_input_file()
    assert part1.solve(input_data) == "qrchgnvjnqjhgnqr"


@pytest.mark.skip(reason="Not yet implemented")
def test_solve_complete_input_part2():
    input_data = testhelper.read_input_file()
    assert part2.solve(input_data) == 0
