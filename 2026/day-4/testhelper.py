from collections.abc import Iterable


def small_input_data() -> Iterable[tuple[str, int]]:
    data = {
        "g??yrvyv": 8,
        "o??v???y": 5,
        "??bg?v??": 4,
        "rgbrgbrgbr": 3,
        "?rv": 2,
        "br": 2,
        "??b?b?": 1,
        "??b?????": 1,
        "???": 1,
        "?r": 1,
        "r?": 1,
        "r": 1,
        """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???""".strip(): 16,
    }
    return tuple((k, v) for k, v in data.items())


def read_input_file():
    with open("input.txt") as f:
        input_data = f.read()
    return input_data
