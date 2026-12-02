import part1
import part2


def main():
    input_data = ""
    with open("input.txt") as f:
        input_data = f.read().strip()
    answer = part1.solve(input_data)
    print(f"Part 1 answer: {answer}")
    answer, program = part2.solve(input_data)
    print(f"Part 2 answer: {answer}")
    print("Part 1 answer with Part 2 program (must match above):", part1.solve(program))


if __name__ == "__main__":
    main()
