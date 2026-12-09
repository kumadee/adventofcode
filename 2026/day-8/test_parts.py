import part1
import part2
import pytest
import testhelper


def test_part1():
    test_input = testhelper.small_input_data()
    expected_output = "dceacbed"
    assert part1.solve(test_input) == expected_output


def test_part2():
    test_input = testhelper.small_input_data()
    expected_output = "edebcaac"
    assert part2.solve(test_input) == expected_output


def test_solve_complete_input_part1():
    input_data = testhelper.read_input_file()
    assert part1.solve(input_data) == "qrchgnvjnqjhgnqr"


def test_solve_complete_input_part2():
    input_data = testhelper.read_input_file()
    assert part2.solve(input_data) == "hgqnvjrchhjqrchg"


@pytest.mark.parametrize(
    "position, expected_step_num",
    [
        (100000000001252, 14142136),
        (26533208, 7285),
        (13340, 163),
        (197, 19),
        (20, 5),
        (100000000001253, 14142136),
        (26533207, 7285),
        (13341, 163),
        (196, 19),
        (21, 5),
        (100000000001254, 14142136),
        (26533206, 7285),
        (13342, 163),
        (195, 19),
        (22, 5),
    ],
)
def test_get_step_num_for_position(position, expected_step_num):
    assert part2.get_step_num_for(8, position) == expected_step_num
