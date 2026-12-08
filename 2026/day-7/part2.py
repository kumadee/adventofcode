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
class LocationsAB:
    location_a: str
    location_b: str


@dataclass
class Location:
    id: str
    coordinates: Coordinates | None = None
    shift: list[Shift] | None = None
    between: list[LocationsAB] | None = None
    after: list[LocationsAB] | None = None
    before: list[LocationsAB] | None = None


all_locations: dict[str, Location] = {}
pending: dict[str, dict[str, int]] = {}


def follow(location: Location) -> Coordinates:
    if location.id not in pending:
        pending[location.id] = {"shift": 0, "between": 0, "after": 0, "before": 0}

    if location.coordinates is not None:
        pending.pop(location.id, None)
        return location.coordinates

    if location.shift is not None and pending[location.id]["shift"] < len(
        location.shift
    ):
        if len(location.shift) == 0:
            raise ValueError(f"{location=} has no shift filled")

        for l in location.shift:
            from_location = all_locations[l.from_location]
            if from_location.coordinates is None and from_location.id not in pending:
                pending[location.id]["shift"] += 1
                from_location.coordinates = follow(from_location)
                pending[location.id]["shift"] -= 1
            if from_location.coordinates is not None:
                location.coordinates = Coordinates(
                    x=from_location.coordinates.x + l.dx,
                    y=from_location.coordinates.y + l.dy,
                )
                break
        if location.coordinates is not None:
            pending.pop(location.id, None)
            return location.coordinates

    if location.between is not None and pending[location.id]["between"] < 2 * len(
        location.between
    ):
        if len(location.between) == 0:
            raise ValueError(f"{location=} has no between filled")
        for l in location.between:
            location_a = all_locations[l.location_a]
            location_b = all_locations[l.location_b]
            if location_a.coordinates is None and location_a.id not in pending:
                pending[location.id]["between"] += 1
                location_a.coordinates = follow(location_a)
                pending[location.id]["between"] -= 1
            if location_b.coordinates is None and location_b.id not in pending:
                pending[location.id]["between"] += 1
                location_b.coordinates = follow(location_b)
                pending[location.id]["between"] -= 1
            if (
                location_a.coordinates is not None
                and location_b.coordinates is not None
            ):
                location.coordinates = Coordinates(
                    x=int((location_a.coordinates.x + location_b.coordinates.x) / 2),
                    y=int((location_a.coordinates.y + location_b.coordinates.y) / 2),
                )
                break
        if location.coordinates is not None:
            pending.pop(location.id, None)
            return location.coordinates

    if location.after is not None and pending[location.id]["after"] < 2 * len(
        location.after
    ):
        if len(location.after) == 0:
            raise ValueError(f"{location=} has no after filled")
        for l in location.after:
            location_a = all_locations[l.location_a]
            location_b = all_locations[l.location_b]
            if location_a.coordinates is None and location_a.id not in pending:
                pending[location.id]["after"] += 1
                location_a.coordinates = follow(location_a)
                pending[location.id]["after"] -= 1
            if location_b.coordinates is None and location_b.id not in pending:
                pending[location.id]["after"] += 1
                location_b.coordinates = follow(location_b)
                pending[location.id]["after"] -= 1

            if (
                location_a.coordinates is not None
                and location_b.coordinates is not None
            ):
                location.coordinates = Coordinates(
                    x=(2 * location_a.coordinates.x - location_b.coordinates.x),
                    y=(2 * location_a.coordinates.y - location_b.coordinates.y),
                )
                break
        if location.coordinates is not None:
            pending.pop(location.id, None)
            return location.coordinates

    if location.before is not None and pending[location.id]["before"] < 2 * len(
        location.before
    ):
        if len(location.before) == 0:
            raise ValueError(f"{location=} has no before filled")
        for l in location.before:
            location_a = all_locations[l.location_a]
            location_b = all_locations[l.location_b]
            if location_a.coordinates is None and location_a.id not in pending:
                pending[location.id]["before"] += 1
                location_a.coordinates = follow(location_a)
                pending[location.id]["before"] -= 1
            if location_b.coordinates is None and location_b.id not in pending:
                pending[location.id]["before"] += 1
                location_b.coordinates = follow(location_b)
                pending[location.id]["before"] -= 1
            if (
                location_a.coordinates is not None
                and location_b.coordinates is not None
            ):
                location.coordinates = Coordinates(
                    x=(2 * location_a.coordinates.x - location_b.coordinates.x),
                    y=(2 * location_a.coordinates.y - location_b.coordinates.y),
                )
                break
        if location.coordinates is not None:
            pending.pop(location.id, None)
            return location.coordinates

    # print(f"{pending=}")
    raise ValueError(f"Can't follow {location=}")


def solve(data: tuple[str, ...], target_loc: str) -> str:
    for line in data:
        match line.split():
            case [loc_id, "is", "at", coordinates]:
                x, y = coordinates.split(",")
                c = Coordinates(int(x), int(y))
                location = all_locations.get(loc_id)
                if location is None:
                    all_locations[loc_id] = Location(id=loc_id, coordinates=c)
                else:
                    location.coordinates = c
            case [loc_id_1, "is", shift, "from", loc_id_2]:
                dx, dy = shift.split(",")
                location = all_locations.get(loc_id_1)
                s1 = Shift(dx=int(dx), dy=int(dy), from_location=loc_id_2)
                if location is None:
                    all_locations[loc_id_1] = Location(id=loc_id_1, shift=[s1])
                else:
                    if location.shift is None:
                        location.shift = []
                    location.shift.append(s1)

                location = all_locations.get(loc_id_2)
                s2 = Shift(dx=-s1.dx, dy=-s1.dy, from_location=loc_id_1)
                if location is None:
                    all_locations[loc_id_2] = Location(id=loc_id_2, shift=[s2])
                else:
                    if location.shift is None:
                        location.shift = []
                    location.shift.append(s2)

            case [loc_id_1, "is", "between", loc_id_2, "and", loc_id_3]:
                location = all_locations.get(loc_id_1)
                b = LocationsAB(location_a=loc_id_2, location_b=loc_id_3)
                if location is None:
                    all_locations[loc_id_1] = Location(
                        id=loc_id_1,
                        between=[b],
                    )
                else:
                    if location.between is None:
                        location.between = []
                    location.between.append(b)
                location = all_locations.get(loc_id_2)
                b = LocationsAB(location_a=loc_id_1, location_b=loc_id_3)
                if location is None:
                    all_locations[loc_id_2] = Location(
                        id=loc_id_2,
                        before=[b],
                    )
                else:
                    if location.before is None:
                        location.before = []
                    location.before.append(b)

                location = all_locations.get(loc_id_3)
                b = LocationsAB(location_a=loc_id_1, location_b=loc_id_2)
                if location is None:
                    all_locations[loc_id_3] = Location(
                        id=loc_id_3,
                        after=[b],
                    )
                else:
                    if location.after is None:
                        location.after = []
                    location.after.append(b)

            case _:
                raise ValueError(f"Unknown value of {line=}")
    for loc in all_locations.values():
        if loc.coordinates is None:
            try:
                follow(loc)
            except ValueError as e:
                print(f"Error following {loc=}: {e}")

    result = all_locations[target_loc].coordinates
    if result is None:
        for loc in all_locations.values():
            print(f"{loc=}")
        print(f"{pending=}")
        raise ValueError(f"Could not find coordinates for {target_loc=}")
    return result.print()
