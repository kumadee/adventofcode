type Mainboard = tuple[str, ...]


def find_time_to_print(board: Mainboard) -> int:
    base_times = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    def position_factor(row_idx, col_idx) -> int:
        return 1 + row_idx + col_idx * 1000

    total_time = 0
    for r_idx, row in enumerate(board):
        total_time += sum(
            base_times.get(tile, 0) * position_factor(r_idx, c_idx)
            for c_idx, tile in enumerate(row)
            if tile not in ["#", "."]
        )
    return total_time


def repair_board(damaged_board: Mainboard) -> Mainboard:
    board = []
    # step 1 - fix corners
    # step 2 -
    return tuple(board)


def solve(data: Mainboard) -> int:
    fixed_board = repair_board(damaged_board=data)
    return find_time_to_print(fixed_board)
