WAYPOINT_SEQUENCE = "roygbv"
WAYPOINT_SEQUENCE_DOUBLED = WAYPOINT_SEQUENCE * 2
DISTANCE_MATRIX = {}


def find_distance(start_wp: str, target_wp: str) -> int:
    distance = 0
    start_idx = WAYPOINT_SEQUENCE_DOUBLED.find(start_wp)
    if start_wp == target_wp:
        start_idx += 1
        distance += 1
    target_idx = WAYPOINT_SEQUENCE_DOUBLED.find(target_wp, start_idx)
    distance += target_idx - start_idx
    return distance


def find_frequency(data: str) -> dict[str, int]:
    frequency: dict[str, int] = {k: 0 for k in WAYPOINT_SEQUENCE}
    for ch in data:
        frequency[ch] = frequency.get(ch, 0) + 1
    return frequency


def solve(data: str) -> tuple:
    # find distances between all waypoints
    for wp in WAYPOINT_SEQUENCE:
        distances = {}
        for t_wp in WAYPOINT_SEQUENCE:
            distances[t_wp] = find_distance(wp, t_wp)
        DISTANCE_MATRIX[wp] = distances

    # print(DISTANCE_MATRIX)

    waypoint_frequencies = find_frequency(data)

    total_distance = 0
    # re-arrange data to maximize total distance
    curr_wp = "r"  # starting point is always red as given
    rearranged_program: list[str] = []
    for _ in range(len(data)):
        # for every waypoint starting from initial, check which max distance
        # neighbour is available. if neighbour is different from current
        # waypoint, then check for it. reduce the neighbour frequency count.
        distances_curr_wp = DISTANCE_MATRIX[curr_wp]
        distance = 0
        while True:
            max_wp = max(distances_curr_wp, key=lambda k: distances_curr_wp.get(k, 0))
            count = waypoint_frequencies[max_wp]
            if count == 0:
                distance = distances_curr_wp.pop(max_wp)
            else:
                distance = distances_curr_wp[max_wp]
                waypoint_frequencies[max_wp] -= 1
                break
        # print(f"curr = {curr_wp}, max = {max_wp}")
        rearranged_program.append(max_wp)
        curr_wp = max_wp
        total_distance += distance
    new_program = "".join(rearranged_program)
    # print(f"old_program = {data}")
    # print(f"new_program = {new_program}")
    return (total_distance, new_program)
