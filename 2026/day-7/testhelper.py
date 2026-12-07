def small_input_data():
    test_input = """
AXE is at 10606,13707
B is +17,-161 from AXE
CUT is -91,+60 from DUNE
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and CUT
F is at 9960,13817
DUNE is between E and B
        """.strip().splitlines()
    return tuple(x.strip() for x in test_input)


def read_input_file():
    with open("input.txt") as f:
        input_data = tuple(x.strip() for x in f)
    return input_data
