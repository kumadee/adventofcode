def small_input_data():
    test_input = """
    Seed: abcde
    Password start: 60
    Password length: 8
        """.strip().splitlines()
    return tuple(x.strip() for x in test_input)


def read_input_file():
    with open("input.txt") as f:
        input_data = tuple(x.strip() for x in f)
    return input_data
