import part1
import part2


def main():
    input_data = ""
    with open("input.txt") as f:
        input_data = tuple(x.strip() for x in f)
    answer = part1.solve(input_data)
    print(f"Part 1 answer: {answer}")
    known_positions = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }
    answer = part2.solve(input_data, "2026", known_positions) == ""
    print(f"Part 2 answer: {answer}")


if __name__ == "__main__":
    main()
