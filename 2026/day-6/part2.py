import math
from collections import deque
from dataclasses import dataclass
from itertools import chain, product


@dataclass
class LightNode:
    id: str
    connected: set[str]
    row: int | None
    column: int | None


def bfs_distances(graph: dict[str, LightNode], start: str):
    """
    Returns a dictionary mapping each node to its shortest distance
    from the start node.
    """
    visited_distances = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        current_dist = visited_distances[node]

        for neighbor in graph[node].connected:
            if neighbor not in visited_distances:
                visited_distances[neighbor] = current_dist + 1
                queue.append(neighbor)

    return visited_distances


def orient(node: LightNode, swap, sign_row, sign_col):
    (r, c) = node.row, node.column
    if r is None or c is None:
        raise ValueError(f"Node {node.id} has no row or column assigned.")
    if swap:
        (r, c) = (c, r)
    return (sign_row * r, sign_col * c)


def solve(
    data: tuple[str, ...], target_id: str, known_positions: dict[str, tuple[int, int]]
) -> str:
    light_ids: dict[str, LightNode] = {}

    for line in data:
        ids = line.split("-")
        from_id = ids[0]
        to_ids = ids[1].split(",")
        if from_id not in light_ids:
            r, c = known_positions.get(from_id, (None, None))
            light_ids[from_id] = LightNode(
                id=from_id, connected=set(to_ids), row=r, column=c
            )

        else:
            light_ids[from_id].connected.update(to_ids)
        for id in to_ids:
            if id not in light_ids:
                r, c = known_positions.get(id, (None, None))
                light_ids[id] = LightNode(id=id, connected={from_id}, row=r, column=c)
            else:
                light_ids[id].connected.add(from_id)

    corners: dict[str, LightNode] = {}
    for k, v in light_ids.items():
        if len(v.connected) == 2:
            corners[k] = v

    sq_grid_length = int(math.sqrt(len(light_ids)))
    # print(f"{sq_grid_length=}")
    corner_ids: list[str] = list(corners.keys())
    corner_0 = corner_ids[0]
    visited_distances_corner_0 = bfs_distances(light_ids, corner_0)
    corner_1 = corner_ids[1]
    for i in range(1, 4):
        corner_1 = corner_ids[i]
        # corner which shares the side
        if visited_distances_corner_0[corner_1] == sq_grid_length - 1:
            break
    visited_distances_corner_1 = bfs_distances(light_ids, corner_1)

    # print(f"{corner_ids=}")
    # print(f"{corner_0=}, {corner_1=}")
    # print(f"{visited_distances_corner_0=}")
    # print(f"{visited_distances_corner_1=}")

    # find row, column for the local grid with corner 0 as origin (0,0)
    for k in chain(known_positions.keys(), [target_id]):
        d0 = visited_distances_corner_0[k]
        d1 = visited_distances_corner_1[k]

        light_ids[k].row = int((d0 + d1 - sq_grid_length + 1) / 2)
        light_ids[k].column = int((d0 - d1 + sq_grid_length - 1) / 2)

    # print(f"{light_ids['1']=}")
    # print(f"{light_ids['2']=}")
    # print(f"{light_ids['3']=}")

    for swap, sign_row, sign_col in product([False, True], [1, -1], [1, -1]):
        position_1 = orient(light_ids["1"], swap, sign_row, sign_col)
        shift = (
            known_positions["1"][0] - position_1[0],
            known_positions["1"][1] - position_1[1],
        )
        # print(f"{swap=}, {sign_row=}, {sign_col=}, {shift=}")

        ok = True
        for id in ["2", "3"]:
            position_id = orient(light_ids[id], swap, sign_row, sign_col)
            shifted_position = (
                position_id[0] + shift[0],
                position_id[1] + shift[1],
            )
            # print(f"{id=}, {position_id=}, {shifted_position=}, {known_positions[id]=}")
            if shifted_position != known_positions[id]:
                ok = False
                break

        if ok:
            position_target = orient(light_ids[target_id], swap, sign_row, sign_col)
            # print(f"{target_id=}, {position_target=}, {shift=}")
            light_ids[target_id].row = position_target[0] + shift[0]
            light_ids[target_id].column = position_target[1] + shift[1]
            break

    light = light_ids[target_id]
    return f"{light.row},{light.column}"
