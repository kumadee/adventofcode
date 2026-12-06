def apply(operation: str, value: int) -> int:
    operation = operation.strip("[]")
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


def solve(data: tuple[str, ...]) -> int:
    seen = {0}
    stack = [0]
    while len(stack) > 0:
        v = stack.pop()
        for button in data:
            w = apply(button, v)
            if w > 9999 or w in seen:
                continue
            seen.add(w)
            stack.append(w)
    return sum(seen)
