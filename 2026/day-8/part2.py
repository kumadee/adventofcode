def sum_of_n(n: int) -> int:
    return n * (n + 1) // 2


def get_step_num_for(seed_len: int, position: int) -> int:
    if position < 0:
        raise ValueError(f"{position=} is less than 0.")
    if len(str(position)) >= seed_len:
        # This is a mathematical formula to find the step number for a given position.
        # The formula is derived from the quadratic equation n^2 + n - 2*position = 0, which gives us the step number n for a given position.
        # It is larger by 1 or 2 steps for small positions.
        return int((-1 + (1 + 8 * position) ** 0.5) // 2) + 1
    n = int((-1 + (1 + 8 * (position - seed_len)) ** 0.5) // 2)
    while seed_len + sum_of_n(n) < position:
        n += 1
    return n


def solve(data: tuple[str, ...]) -> str:
    seed: str = ""
    password_start: int = 0
    password_length: int = 0
    for line in data:
        match line.split(":", 1):
            case ["Seed", value]:
                seed = value.strip()
            case ["Password start", value]:
                password_start = int(value.strip())
            case ["Password length", value]:
                password_length = int(value.strip())
            case _:
                raise ValueError(f"Unknown value of {line=}")
    password_start += 100_000_000_000_000  # given in the part-2 challenge
    # each step adds that much number of letters which can be calculated
    # using n*(n+1)/2.
    # Step N will add N chars
    # ---
    # before length is : len(seed)+(n*(n-1)//2)
    # new length is    : len(seed)+(n*(n+1)//2)
    password = ""
    for k in range(password_length):
        curr_pos = password_start + k
        while curr_pos > len(seed):
            n = get_step_num_for(len(seed), curr_pos)
            # print(f"{curr_pos=}, {n=}")
            length_before = len(seed) + (n - 1) * n // 2
            k = curr_pos - length_before - 1
            curr_pos = 2 * n - 1 - k
        if curr_pos > len(seed):
            raise ValueError(f"{curr_pos=} is greater than {len(seed)=}")
        password += seed[curr_pos - 1]

    return password
