from collections.abc import Iterable
from functools import reduce


def find_N_most_common_ids(ids: Iterable[str], N: int) -> list[int]:
    frequency: dict[str, int] = {}
    for id in ids:
        if not id.isnumeric():
            raise ValueError(f"{id} is not a number.")
        frequency[id] = frequency.get(id, 0) + 1
    most_common_ids: list[int] = []
    for i in range(N):
        max_value: str = min(frequency, key=lambda k: frequency.get(k, 0))
        most_common_ids.append(int(max_value))
        frequency.pop(max_value)
    return most_common_ids


def solve(data: list[str]) -> int:
    container_ids = (x.strip() for x in data)
    three_most_common_ids = find_N_most_common_ids(container_ids, 3)
    return reduce(lambda x, y: x * y, three_most_common_ids)
