import part1
import part2
import pytest
import testhelper


@pytest.mark.parametrize(("expected_output", "grid"), testhelper.small_input_data())
def test_part1(grid, expected_output):
    assert part1.solve(grid) == expected_output


# def test_part2():
#    for expected_output, grid in testhelper.small_input_data():
#        assert part2.solve(grid) == expected_output


def test_solve_complete_input_part1():
    input_data = testhelper.read_input_file()
    assert part1.solve(input_data) == 398


# def test_solve_complete_input_part2():
#    input_data = testhelper.read_input_file()
#    assert part2.solve(input_data) == 0
