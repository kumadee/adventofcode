from dataclasses import dataclass


@dataclass(frozen=True)
class Coordinates:
    x: int
    y: int

    def print(self):
        return f"{self.x},{self.y}"


@dataclass(frozen=True)
class Shift:
    dx: int
    dy: int
    from_location: str


@dataclass(frozen=True)
class Between:
    location_a: str
    location_b: str


@dataclass
class Location:
    id: str
    coordinates: Coordinates | None = None
    shift: Shift | None = None
    between: Between | None = None


all_locations: dict[str, Location] = {}


def follow(location: Location) -> Coordinates:
    if location.coordinates is not None:
        return location.coordinates
    elif location.shift is not None:
        from_location = all_locations[location.shift.from_location]
        if from_location.coordinates is None:
            from_location.coordinates = follow(from_location)
        location.coordinates = Coordinates(
            x=from_location.coordinates.x + location.shift.dx,
            y=from_location.coordinates.y + location.shift.dy,
        )
        return location.coordinates
    elif location.between is not None:
        location_a = all_locations[location.between.location_a]
        location_b = all_locations[location.between.location_b]
        if location_a.coordinates is None:
            location_a.coordinates = follow(location_a)
        if location_b.coordinates is None:
            location_b.coordinates = follow(location_b)
        location.coordinates = Coordinates(
            x=int((location_a.coordinates.x + location_b.coordinates.x) / 2),
            y=int((location_a.coordinates.y + location_b.coordinates.y) / 2),
        )
        return location.coordinates
    else:
        raise ValueError(f"Can't follow {location=}")


def solve(data: tuple[str, ...], target_loc: str) -> str:
    for line in data:
        match line.split():
            case [location, "is", "at", coordinates]:
                x, y = coordinates.split(",")
                all_locations[location] = Location(
                    id=location, coordinates=Coordinates(int(x), int(y))
                )
            case [location_1, "is", shift, "from", location_2]:
                dx, dy = shift.split(",")
                all_locations[location_1] = Location(
                    id=location_1,
                    shift=Shift(dx=int(dx), dy=int(dy), from_location=location_2),
                )
            case [location_1, "is", "between", location_2, "and", location_3]:
                all_locations[location_1] = Location(
                    id=location_1,
                    between=Between(location_a=location_2, location_b=location_3),
                )
            case _:
                raise ValueError(f"Unknown value of {line=}")
    return follow(all_locations[target_loc]).print()
