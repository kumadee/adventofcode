mainboards = (
    {
        "damaged": (
            "...#..",
            "......",
            "F...F.",
            "L..7..",
            "......",
            "...#..",
        ),
        "fixed": (
            "F-7#F7",
            "L.....",
            "F..JF.",
            "L..7..",
            "F.....",
            "L-J#LJ",
        ),
        "time_to_print": 290521,
    },
    {
        "damaged": (
            "...",
            ".#.",
            "...",
        ),
        "fixed": (
            "F-7",
            "|#|",
            "L-J",
        ),
        "time_to_print": 50104,
    },
    {
        "damaged": (
            "..........",
            ".|.F..|...",
            "..|....-..",
            "...L.F-..J",
            "L...#...-.",
            ".....-...|",
            "..7#L..|..",
            "|.........",
            "..||..-.-.",
            "..........",
        ),
        "fixed": (
            "F7F-.....7",
            "|||F..|L..",
            "..||FJL-..",
            "...LJF-..J",
            "L..7#L..-7",
            "F..JF-.F7|",
            "|F7#L..|||",
            "|||F...JLJ",
            "||||..---7",
            "LJLJL----J",
        ),
        "time_to_print": 1853455,
    },
)


def small_input_data():
    return tuple(
        (board["damaged"], board["fixed"], board["time_to_print"])
        for board in mainboards
    )


def read_input_file():
    with open("input.txt") as f:
        input_data = tuple(x.strip() for x in f)
    return input_data
