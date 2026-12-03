type Point = tuple[int, int]
MAX_ROWS = 0
MAX_COLUMNS = 0


def find_tree_coordinates(data: str) -> set[Point]:
    global MAX_COLUMNS, MAX_ROWS
    trees = set()
    grid = data.strip().splitlines()
    MAX_ROWS = len(grid)
    MAX_COLUMNS = len(grid[0])
    for y, row in enumerate(grid):
        for x, column in enumerate(row):
            if column == "#":
                trees.add((x, y))
    return trees


def count_squares(trees: set[Point]) -> int:
    count = 0
    points = list(trees)
    for i, point_a in enumerate(points):
        for j, point_b in enumerate(points):
            # ignore same point
            if i == j:
                continue
            # if AB is a side then turning it by 90deg
            # we get BC and AD, which gives us C & D.
            # (dx, dy) turned 90 deg is (-dy, dx)
            # dx = how far right
            # dy = how far down
            dx = point_b[0] - point_a[0]
            dy = point_b[1] - point_a[1]
            # ignore duplicate counting of squares
            if dx <= 0 or dy < 0:
                continue
            point_c = (point_b[0] - dy, point_b[1] + dx)
            point_d = (point_a[0] - dy, point_a[1] + dx)

            # print(f"{point_a=},{point_b=},{point_c=},{point_d=}")
            # print(f"{dx=},{dy=}")

            # ignore off map points, they will not exist
            if (
                0 > point_c[0] >= MAX_COLUMNS
                or 0 > point_c[1] >= MAX_ROWS
                or 0 > point_d[0] >= MAX_COLUMNS
                or 0 > point_d[1] >= MAX_ROWS
            ):
                continue

            if point_c in points and point_d in points:
                count += 1
    return count


def solve(data: str) -> int:
    trees = find_tree_coordinates(data)
    # print(trees)
    return count_squares(trees)
