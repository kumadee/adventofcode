def small_input_data():
    test_input = """
    7-8
    6-9,8
    1-4,6
    5-7,6,2
    9-2,4
    3-1
    8-3
        """.strip().splitlines()
    return tuple(x.strip() for x in test_input)


def read_input_file():
    with open("input.txt") as f:
        input_data = tuple(x.strip() for x in f)
    return input_data
