from collections.abc import Iterable
from itertools import product


def get_combinations(operations: tuple[str, ...], max_length: int) -> Iterable[str]:
    return (
        " ".join(c)
        for r in range(1, max_length + 1)
        for c in product(operations, repeat=r)
        if c[0][1:2].isdigit()  # operation starts with digit
    )


def apply(operation: str, value: int) -> int:
    if "->" in operation:
        a, b = operation.split("->", 1)
        return int(str(value).replace(a, b))
    elif operation.startswith("*"):
        return value * int(operation[1:])
    elif operation.startswith("/"):
        return int(value / int(operation[1:]))
    elif operation == "oct":
        return int(f"{value:o}")
    elif operation == "bksp":
        return int(value / 10)
    elif operation.isdigit():
        return value * 10 + int(operation)
    else:
        raise ValueError(f"Invalid {operation=} for {value=}")


def handle_operation(raw_ops: str) -> int:
    value = 0
    for raw_op in raw_ops.split():
        operation = raw_op.strip("[]")
        value = apply(operation, value)
    return value


def solve(data: tuple[str, ...]) -> int:
    num_of_button_presses = 3
    raw_operations = get_combinations(data, num_of_button_presses)
    results = set()
    for operation in raw_operations:
        result = handle_operation(operation)
        # print(f"{operation=}, {result=}")
        results.add(result)
    return sum(results)
