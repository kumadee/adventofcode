from sympy import Symbol, linsolve


class UnresolvedLocationError(Exception):
    pass


def solve(data: tuple[str, ...], target_id: str) -> str:
    locations: dict[str, Symbol] = {}
    x_equations = []
    y_equations = []

    def variable(location_id: str) -> Symbol:
        if location_id not in locations:
            locations[location_id] = Symbol(location_id)
        return locations[location_id]

    for line in data:
        x: int
        y: int
        expression: Symbol
        match line.split():
            case [location_id, "is", "at", coordinates]:
                x, y = map(int, coordinates.split(","))
                expression = variable(location_id)
            case [location_id, "is", shift, "from", source_id]:
                x, y = map(int, shift.split(","))
                expression = variable(location_id) - variable(source_id)
            case [location_id, "is", "between", first_id, "and", second_id]:
                x, y = 0, 0
                expression = (
                    2 * variable(location_id) - variable(first_id) - variable(second_id)
                )
            case _:
                raise ValueError(f"Unknown value of {line=}")
        x_equations.append(expression - x)
        y_equations.append(expression - y)

    if target_id not in locations:
        raise UnresolvedLocationError(f"Unknown location: {target_id}")

    variables = tuple(locations.values())
    target_index = variables.index(locations[target_id])
    coordinates = []
    for equations in (x_equations, y_equations):
        solutions = linsolve(equations, variables)
        if not solutions:
            raise ValueError("Location instructions are inconsistent")
        coordinate = next(iter(solutions))[target_index]
        if coordinate.free_symbols:
            raise UnresolvedLocationError(
                f"Coordinates are not uniquely determined for {target_id}"
            )
        coordinates.append(str(coordinate))

    return ",".join(coordinates)
