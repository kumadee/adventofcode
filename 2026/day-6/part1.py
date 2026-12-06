from dataclasses import dataclass
from itertools import chain


@dataclass
class LightNode:
    id: str
    connected: set[str]
    # def __init__(self, connected: set[str]):
    #    self.connected: set[str] = connected


def solve(data: tuple[str, ...]) -> str:
    light_ids: dict[str, LightNode] = {}

    for line in data:
        ids = line.split("-")
        from_id = ids[0]
        to_ids = ids[1].split(",")
        if from_id not in light_ids:
            light_ids[from_id] = LightNode(id=from_id, connected=set(to_ids))
        else:
            light_ids[from_id].connected.update(to_ids)
        for id in to_ids:
            if id not in light_ids:
                light_ids[id] = LightNode(id=id, connected={from_id})
            else:
                light_ids[id].connected.add(from_id)

    # peel the outer layers until last center element remains
    while len(light_ids) > 1:
        # Outer layer has the following characteristic
        # - corners nodes have only 2 edges
        # - nodes on the border have only 3 edges
        # we identify the nodes of the outer layer and then remove them.
        corners = {}
        border_nodes = {}
        for k, v in light_ids.items():
            match len(v.connected):
                case 2:
                    corners[k] = v
                case 3:
                    border_nodes[k] = v
        # remove the corners and border_nodes
        for k, v in chain(corners.items(), border_nodes.items()):
            connected_ids = v.connected
            for id in connected_ids:
                light_ids[id].connected.remove(k)
            light_ids.pop(k)

    if len(light_ids) != 1:
        raise ValueError(f"More than 1 items in {light_ids=}")
    return light_ids.popitem()[0]
