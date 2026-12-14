from collections import deque

type Mainboard = tuple[str, ...]


def find_time_to_print(board: Mainboard) -> int:
    base_types = {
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
            base_types.get(tile, 0) * position_factor(r_idx, c_idx)
            for c_idx, tile in enumerate(row)
            if tile not in ["#", "."]
        )
    return total_time


def repair_board(board: Mainboard) -> Mainboard:
    damaged_board = tuple([list(r) for r in board])

    UP_TRACES = frozenset(("|", "L", "J"))
    DOWN_TRACES = frozenset(("|", "F", "7"))
    LEFT_TRACES = frozenset(("-", "J", "7"))
    RIGHT_TRACES = frozenset(("-", "F", "L"))
    GOOD_TRACES = UP_TRACES.union(DOWN_TRACES).union(LEFT_TRACES).union(RIGHT_TRACES)
    DAMAGED_TRACE = frozenset({"."})

    def eval_tile(x: int, y: int) -> str:
        up_trace: str | None = damaged_board[y - 1][x] if y - 1 >= 0 else None
        up: bool = up_trace in DOWN_TRACES.union(DAMAGED_TRACE)

        down_trace: str | None = (
            damaged_board[y + 1][x] if y + 1 < len(damaged_board) else None
        )
        down: bool = down_trace in UP_TRACES.union(DAMAGED_TRACE)

        left_trace: str | None = damaged_board[y][x - 1] if x - 1 >= 0 else None
        left: bool = left_trace in RIGHT_TRACES.union(DAMAGED_TRACE)

        right_trace: str | None = (
            damaged_board[y][x + 1] if x + 1 < len(damaged_board) else None
        )
        right: bool = right_trace in LEFT_TRACES.union(DAMAGED_TRACE)

        # print(f"({x},{y}) {damaged_board[y]=} {up=}, {down=}, {left=}, {right=}")

        if (
            up
            and down
            and (
                {up_trace, down_trace}.issubset(GOOD_TRACES) or (not left and not right)
            )
        ):
            return next(iter(UP_TRACES.intersection(DOWN_TRACES)))
        if (
            up
            and left
            and (
                {up_trace, left_trace}.issubset(GOOD_TRACES) or (not down and not right)
            )
        ):
            return next(iter(UP_TRACES.intersection(LEFT_TRACES)))
        if (
            up
            and right
            and (
                {up_trace, right_trace}.issubset(GOOD_TRACES) or (not down and not left)
            )
        ):
            return next(iter(UP_TRACES.intersection(RIGHT_TRACES)))
        if (
            down
            and left
            and (
                {down_trace, left_trace}.issubset(GOOD_TRACES) or (not up and not right)
            )
        ):
            return next(iter(DOWN_TRACES.intersection(LEFT_TRACES)))
        if (
            down
            and right
            and (
                {down_trace, right_trace}.issubset(GOOD_TRACES) or (not up and not left)
            )
        ):
            return next(iter(DOWN_TRACES.intersection(RIGHT_TRACES)))
        if (
            left
            and right
            and (
                {left_trace, right_trace}.issubset(GOOD_TRACES) or (not up and not down)
            )
        ):
            return next(iter(LEFT_TRACES.intersection(RIGHT_TRACES)))
        return "."

    work_queue: deque[tuple[int, int]] = deque(
        [
            (x, y)
            for y, row in enumerate(board)
            for x, col in enumerate(row)
            if col == "."
        ]
    )
    while work_queue:
        x, y = work_queue.popleft()
        if damaged_board[y][x] != ".":
            continue

        result = eval_tile(x, y)
        if result == ".":
            continue
        damaged_board[y][x] = result
        # get its remaining unfixed neighbours
        # and add to the work queue.
        if y - 1 >= 0 and damaged_board[y - 1][x] == ".":
            work_queue.append((x, y - 1))

        if y + 1 < len(damaged_board) and damaged_board[y + 1][x] == ".":
            work_queue.append((x, y + 1))

        if x - 1 >= 0 and damaged_board[y][x - 1] == ".":
            work_queue.append((x - 1, y))

        if x + 1 < len(damaged_board) and damaged_board[y][x + 1] == ".":
            work_queue.append((x + 1, y))

    repaired_board = tuple("".join(row) for row in damaged_board)
    return repaired_board


def render_board(board: Mainboard) -> None:
    print("\n".join(board))


def solve(data: Mainboard, show: bool = False) -> int:
    fixed_board = repair_board(data)
    if show:
        render_board(fixed_board)
    return find_time_to_print(fixed_board)
