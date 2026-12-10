import part1
import part2
import pytest
import testhelper


@pytest.mark.parametrize(
    ("damaged_board", "fixed_board", "time_to_print"), testhelper.small_input_data()
)
def test_part1(damaged_board, fixed_board, time_to_print):
    assert part1.solve(damaged_board) == time_to_print


@pytest.mark.parametrize(
    ("damaged_board", "fixed_board", "time_to_print"), testhelper.small_input_data()
)
def test_part1_repair_board(damaged_board, fixed_board):
    assert part1.solve(damaged_board) == fixed_board


@pytest.mark.skip(reason="Not yet implemented")
def test_part2():
    expected_output = ""
    assert part2.solve(()) == expected_output


@pytest.mark.skip(reason="Not yet implemented")
def test_solve_complete_input_part1():
    input_data = testhelper.read_input_file()
    assert part1.solve(input_data) == 0


@pytest.mark.skip(reason="Not yet implemented")
def test_solve_complete_input_part2():
    input_data = testhelper.read_input_file()
    assert part2.solve(input_data) == 0
