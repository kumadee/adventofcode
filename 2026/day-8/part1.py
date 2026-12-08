def generate_pwd_string(seed: str, max_length: int) -> str:
    result: str = seed
    step_num: int = 0
    while len(result) < max_length:
        i = step_num
        step_num += 1
        _slice = result[i : i + step_num]
        reversed_slice = _slice[::-1]
        result += reversed_slice
        # print(f'{step_num=}, {_slice=}, {reversed_slice=}, {result=}')
    return result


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
    text_max_len = password_start + password_length
    text = generate_pwd_string(seed, text_max_len)
    if len(text) < (text_max_len):
        raise ValueError(f"{len(text)=} is not larger than {text_max_len=}")
    return text[password_start - 1 : text_max_len - 1]
