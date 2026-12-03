from pathlib import Path

script_dir = Path(__file__).resolve().parent


def read_input(test: bool):
    filename = "test_input.txt" if test else "input.txt"
    with open(script_dir / filename, "r") as file:
        pass
    return


def part1(test: bool = False):
    x = read_input(test=test)


def part2(test: bool = False):
    x = read_input(test=test)


if __name__ == "__main__":
    test = True

    print("Part 1:")
    part1(test=test)

    print("Part 2:")
    part2(test=test)
