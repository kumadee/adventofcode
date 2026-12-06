def small_input_data():
    test_input = "[9] [*9] [/2] [1->9] [oct] [bksp]".strip().split()
    return tuple(x.strip() for x in test_input)


def read_input_file():
    with open("input.txt") as f:
        input_data = tuple(x.strip() for x in f.read().split())
    return input_data
