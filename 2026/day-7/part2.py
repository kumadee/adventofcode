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
pending: set[str] = set()


def follow(location: Location) -> Coordinates:
    print(f"-> {location=}")
    print(f"{pending=}")
    pending.add(location.id)
    if location.coordinates is not None:
        return location.coordinates
    elif location.shift is not None:
        if len(location.shift) == 0:
            raise ValueError(f"{location=} has no shift filled")
        for l in location.shift:
            from_location = all_locations[l.from_location]
            if from_location.coordinates is None and from_location.id not in pending:
                pending.add(from_location.id)
                from_location.coordinates = follow(from_location)
                pending.discard(from_location.id)
                location.coordinates = Coordinates(
                    x=from_location.coordinates.x + l.dx,
                    y=from_location.coordinates.y + l.dy,
                )
        if location.coordinates is None:
            raise ValueError(f"Can't determine coordinates for {location=}")
        pending.discard(location.id)
        return location.coordinates
    elif location.between is not None:
        if len(location.between) == 0:
            raise ValueError(f"{location=} has no between filled")
        for l in location.between:
            location_a = all_locations[l.location_a]
            location_b = all_locations[l.location_b]
            if location_a.coordinates is None and location_a.id not in pending:
                pending.add(location_a.id)
                location_a.coordinates = follow(location_a)
                pending.discard(location_a.id)
            if location_b.coordinates is None and location_b.id not in pending:
                pending.add(location_b.id)
                location_b.coordinates = follow(location_b)
                pending.discard(location_b.id)
            if (
                location_a.coordinates is not None
                and location_b.coordinates is not None
            ):
                location.coordinates = Coordinates(
                    x=int((location_a.coordinates.x + location_b.coordinates.x) / 2),
                    y=int((location_a.coordinates.y + location_b.coordinates.y) / 2),
                )
        if location.coordinates is None:
            raise ValueError(f"Can't determine coordinates for {location=}")
        pending.discard(location.id)
        return location.coordinates
    elif location.after is not None:
        if len(location.after) == 0:
            raise ValueError(f"{location=} has no after filled")
        for l in location.after:
            location_a = all_locations[l.location_a]
            location_b = all_locations[l.location_b]
            if location_a.coordinates is None:
                pending.add(location_a.id)
                location_a.coordinates = follow(location_a)
                pending.discard(location_a.id)
            if location_b.coordinates is None:
                pending.add(location_b.id)
                location_b.coordinates = follow(location_b)
                pending.discard(location_b.id)
            if (
                location_a.coordinates is not None
                and location_b.coordinates is not None
            ):
                location.coordinates = Coordinates(
                    x=(2 * location_a.coordinates.x - location_b.coordinates.x),
                    y=(2 * location_a.coordinates.y - location_b.coordinates.y),
                )
        if location.coordinates is None:
            raise ValueError(f"Can't determine coordinates for {location=}")
        pending.discard(location.id)
        return location.coordinates
    elif location.before is not None:
        if len(location.before) == 0:
            raise ValueError(f"{location=} has no before filled")
        for l in location.before:
            location_a = all_locations[l.location_a]
            location_b = all_locations[l.location_b]
            if location_a.coordinates is None:
                pending.add(location_a.id)
                location_a.coordinates = follow(location_a)
                pending.discard(location_a.id)
            if location_b.coordinates is None:
                pending.add(location_b.id)
                location_b.coordinates = follow(location_b)
                pending.discard(location_b.id)
            if (
                location_a.coordinates is not None
                and location_b.coordinates is not None
            ):
                location.coordinates = Coordinates(
                    x=(2 * location_a.coordinates.x - location_b.coordinates.x),
                    y=(2 * location_a.coordinates.y - location_b.coordinates.y),
                )
        if location.coordinates is None:
            raise ValueError(f"Can't determine coordinates for {location=}")
        pending.discard(location.id)
        return location.coordinates
    else:
        raise ValueError(f"Can't follow {location=}")


def solve(data: tuple[str, ...]) -> str:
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
    # for loc in all_locations.values():
    #    print(loc)
    return follow(all_locations["X"]).print()
