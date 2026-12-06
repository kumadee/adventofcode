import part1
import part2
import testhelper


def main():
    input_data = testhelper.read_input_file()
    answer = part1.solve(input_data)
    print(f"Part 1 answer: {answer}")
    answer = part2.solve(input_data)
    print(f"Part 2 answer: {answer}")


if __name__ == "__main__":
    main()
