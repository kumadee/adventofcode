import part1
import part2


def main():
    input_data = ""
    with open("input.txt") as f:
        input_data = tuple(x.strip() for x in f)
    answer = part1.solve(input_data, "SHOVEL")
    print(f"Part 1 answer: {answer}")
    answer = part2.solve(input_data, "X")
    print(f"Part 2 answer: {answer}")


if __name__ == "__main__":
    main()
