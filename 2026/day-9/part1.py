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

    TRACE_PORTS = {
        "|": frozenset("UD"),
        "-": frozenset("LR"),
        "F": frozenset("DR"),
        "7": frozenset("DL"),
        "L": frozenset("UR"),
        "J": frozenset("UL"),
    }
    DIRECTIONS = (
        ("U", -1, 0, "D"),
        ("D", 1, 0, "U"),
        ("L", 0, -1, "R"),
        ("R", 0, 1, "L"),
    )

    def eval_tile(x: int, y: int) -> str | None:
        required_ports: set[str] = set()
        forbidden_ports: set[str] = set()

        for port, dy, dx, neighbor_port in DIRECTIONS:
            neighbor_y = y + dy
            neighbor_x = x + dx
            if not (0 <= neighbor_y < len(damaged_board)) or not (
                0 <= neighbor_x < len(damaged_board[neighbor_y])
            ):
                forbidden_ports.add(port)
                continue

            neighbor = damaged_board[neighbor_y][neighbor_x]
            if neighbor == "#":
                forbidden_ports.add(port)
            elif neighbor == ".":
                continue
            elif neighbor_port in TRACE_PORTS[neighbor]:
                required_ports.add(port)
            else:
                forbidden_ports.add(port)

        candidates = [
            shape
            for shape, ports in TRACE_PORTS.items()
            if required_ports.issubset(ports) and ports.isdisjoint(forbidden_ports)
        ]

        if len(candidates) == 0:
            raise ValueError(f"No valid trace shape at ({x}, {y})")
        if len(candidates) == 1:
            return candidates[0]
        return None

    queued = [bytearray(len(row)) for row in damaged_board]
    work_queue: deque[tuple[int, int]] = deque()
    for y, row in enumerate(damaged_board):
        for x, tile in enumerate(row):
            if tile == ".":
                work_queue.append((x, y))
                queued[y][x] = 1

    while len(work_queue) > 0:
        x, y = work_queue.popleft()
        queued[y][x] = 0
        if damaged_board[y][x] != ".":
            continue

        result = eval_tile(x, y)
        if result is None:
            continue
        damaged_board[y][x] = result
        # get its remaining unfixed neighbours
        # and add to the work queue.
        for _, dy, dx, _ in DIRECTIONS:
            neighbor_y = y + dy
            neighbor_x = x + dx
            if not (0 <= neighbor_y < len(damaged_board)) or not (
                0 <= neighbor_x < len(damaged_board[neighbor_y])
            ):
                continue

            if (
                damaged_board[neighbor_y][neighbor_x] == "."
                and queued[neighbor_y][neighbor_x] == 0
            ):
                work_queue.append((neighbor_x, neighbor_y))
                queued[neighbor_y][neighbor_x] = 1

    repaired_board = tuple("".join(row) for row in damaged_board)
    return repaired_board


def render_board(board: Mainboard) -> None:
    print("\n".join(board))


def solve(data: Mainboard, show: bool = False) -> int:
    fixed_board = repair_board(data)
    if show:
        render_board(fixed_board)
    return find_time_to_print(fixed_board)
