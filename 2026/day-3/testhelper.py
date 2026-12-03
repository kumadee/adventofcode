def small_input_data():
    test_grids = {
        1: [
            # 1 square
            """
            #.###
            .##.#
            ##.##
            .#.#.
            .##.#
            """,
            """
            .....
            .....
            .##..
            .##..
            .....
            """,
            """
            #...#
            .....
            .....
            .....
            #...#
            """,
            """
            .#..#
            .....
            .....
            .#..#
            .....
            """,
        ],
        # 2 squares
        2: [
            """
            #..#
            .##.
            .##.
            #..#
            """,
            """
            #...#
            .....
            ..#.#
            .....
            #.#.#
            """,
            """
            #...#..
            .......
            ..#...#
            .......
            #...#..
            .......
            ..#...#
            """,
            """
            .##..
            .##.#
            .....
            #.##.
            ..##.
            """,
        ],
        # 5 squares
        5: [
            """
            #.#.#
            .....
            #.#.#
            .....
            #.#.#
            """
        ],
        30: [
            # 30 squares
            """
            #####
            #####
            #####
            #####
            #####
            """
        ],
    }

    return tuple(
        [
            (k, "\n".join(x.strip() for x in grid.splitlines()))
            for k, v in test_grids.items()
            for grid in v
        ]
    )


def read_input_file():
    with open("input.txt") as f:
        input_data = f.read().strip()
    return input_data
