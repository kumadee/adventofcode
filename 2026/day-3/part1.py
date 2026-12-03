type Row = list[int]
type Grid = list[Row]

from dataclasses import dataclass


@dataclass
class Matrix:
    grid: Grid
    column_count: int
    row_count: int

    def is_square(self, x: int, y: int, k: int) -> bool:
        x_k = x + k
        y_k = y + k

        if x_k >= self.row_count or y_k >= self.column_count:
            return False
            # raise ValueError(
            #    f"x+k or y+k ({x=},{y=},{k=}) exceeds the overall grid size ({self.column_count},{self.row_count})"
            # )
        # square exists if all below conditions are true
        # (x+k, y) is 1
        # (x, y+k) is 1
        # (x+k, y+k) is 1
        # NOTE: in the datastructure x,y notations are shuffled
        return (
            self.grid[y][x_k] == 1
            and self.grid[y_k][x] == 1
            and self.grid[y_k][x_k] == 1
        )


def create_matrix(data: str) -> Matrix:
    grid = []
    prev_row_count = None
    for line in data.strip().splitlines():
        row = [1 if v == "#" else 0 for v in line.strip()]
        if prev_row_count is not None and prev_row_count != len(row):
            raise ValueError(f"{prev_row_count=} != {len(row)=}")
        grid.append(row)
    matrix = Matrix(grid, len(grid[0]), len(grid))
    return matrix


def count_squares(matrix: Matrix) -> int:
    total_sq_count = 0
    max_sq_len = min([matrix.column_count, matrix.row_count])
    # for each vertex 1 (tree), check if a square of given unit length exists
    for y, row in enumerate(matrix.grid):
        for x, v in enumerate(row):
            if v == 0 or x == matrix.row_count - 1:
                continue
            for k in range(1, max_sq_len - x):
                if matrix.is_square(x, y, k):
                    total_sq_count += 1
    return total_sq_count


def solve(data: str) -> int:
    matrix = create_matrix(data)
    return count_squares(matrix)
