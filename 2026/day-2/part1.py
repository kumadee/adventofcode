def solve(program: str) -> int:
    waypoint_sequence = "roygbv"
    sequence_size = len(waypoint_sequence)
    total_distance = 0
    # obbvb
    # 1 + 3 + 6 + 1 + 5 = 16
    path = waypoint_sequence * 2
    prev = waypoint_sequence[0]
    for wp in program:
        curr_position = path.find(wp, 1 if prev == wp else 0)
        if curr_position < 0:
            raise ValueError(f"{wp} not found in {path}")
        distance = curr_position
        if curr_position == 0:
            distance += 1
        next_slice = path[curr_position:]
        if len(next_slice) <= sequence_size:
            path = next_slice + waypoint_sequence
        else:
            path = next_slice
        # print(wp, curr_position, distance, path)
        prev = wp
        total_distance += distance
    return total_distance
