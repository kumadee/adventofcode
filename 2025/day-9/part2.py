from dataclasses import dataclass


@dataclass
class Point:
    row: int
    col: int


def find_rect_area(p1: Point, p2: Point) -> int:
    x, y = abs(p1.row - p2.row) + 1, abs(p1.col - p2.col) + 1
    return x * y


def is_red_or_green_tile(p: Point, row2: int, tiles) -> bool:
    row, col = p.row, p.col
    # p is a red tile, if row, col exists in tiles
    if col in tiles[row]:
        return True
    # p is a green tile, if it is between 2 red tiles
    # TODO
    cols1 = tiles[row]
    cols2 = tiles[row2]

    return False


def solve(data: list[str]) -> int:
    red_tiles = {}
    for entry in data:
        col, row = entry.split(",")
        col, row = int(col), int(row)
        if row not in red_tiles:
            red_tiles[row] = []
        red_tiles[row].append(col)
    for key in red_tiles:
        red_tiles[key] = sorted(red_tiles[key])
    sorted_keys = sorted(red_tiles.keys())

    # print()
    # for key in sorted_keys:
    #    print(f"{key} => {red_tiles[key]}")

    max_area = 0
    half_length = len(sorted_keys) // 2
    # for i, row1 in enumerate(sorted_keys[: len(sorted_keys) - 1]):
    for row1 in sorted_keys[:half_length]:
        col1 = red_tiles[row1]
        # for row2 in sorted_keys[i+1:]:
        for row2 in sorted_keys[half_length:]:
            col2 = red_tiles[row2]
            for _col1 in col1:
                for _col2 in col2:
                    p1, p2 = Point(row=row1, col=_col1), Point(row=row2, col=_col2)
                    p3, p4 = Point(row=row1, col=_col2), Point(row=row2, col=_col1)
                    _area = find_rect_area(p1, p2)
                    # print(f"{p1}, {p2} => {_area}")
                    if (
                        _area > max_area
                        and is_red_or_green_tile(p3, row2, red_tiles)
                        and is_red_or_green_tile(p4, row1, red_tiles)
                    ):
                        max_area = _area
    return max_area
