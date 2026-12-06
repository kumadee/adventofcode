from itertools import product


def get_combinations(operations: tuple[str, ...], max_length: int) -> tuple[str, ...]:
    return tuple(
        [
            " ".join(c)
            for r in range(1, max_length + 1)
            for c in product(operations, repeat=r)
            # if c[0].strip("[]").isdigit()
        ]
    )


def handle_operation(raw_ops: str) -> int:
    value = 0
    for raw_op in raw_ops.split():
        operation = raw_op.strip("[]")

        if "->" in operation:
            a, b = operation.split("->", 1)
            value = int(str(value).replace(a, b))
        elif operation.startswith("*"):
            value = value * int(operation[1:])
        elif operation.startswith("/"):
            value = int(value / int(operation[1:]))
        elif operation == "oct":
            value = int(f"{value:o}")
        elif operation == "bksp":
            value = int(value / 10)
        elif operation.isdigit():
            value = value * 10 + int(operation)
        else:
            raise ValueError(f"Invalid {raw_op=} for {raw_ops=}")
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
