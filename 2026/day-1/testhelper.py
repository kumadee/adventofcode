def small_input_data():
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
    return tuple(x.strip() for x in test_input)


def read_input_file():
    with open("input.txt") as f:
        input_data = tuple(x.strip() for x in f)
    return input_data
