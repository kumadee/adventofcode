import sys

import part1
import part2


def main():
    input_data = ""
    with open("input.txt") as f:
        input_data = tuple(x.strip() for x in f)
    show = False
    if len(sys.argv) > 1 and sys.argv[1] == "-p":
        show = True
    answer = part1.solve(input_data, show)
    print(f"Part 1 answer: {answer}")
    answer = part2.solve(input_data)
    print(f"Part 2 answer: {answer}")


if __name__ == "__main__":
    main()
