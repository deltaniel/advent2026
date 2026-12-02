from pathlib import Path

script_dir = Path(__file__).resolve().parent


def read_input() -> str:
    instructions = ""

    with open(script_dir / "input.txt", "r") as file:
        instructions = next(file).strip()

    return instructions


states = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

lookup = [
    [6, 1, 2, 3, 4, 5], # r
    [5, 6, 1, 2, 3, 4], # o
    [4, 5, 6, 1, 2, 3], # y
    [3, 4, 5, 6, 1, 2], # g
    [2, 3, 4, 5, 6, 1], # b
    [1, 2, 3, 4, 5, 6], # v
]


def compute_dist(c: str, n: str) -> int:
    return lookup[states[c]][states[n]]


def part1():
    instructions = read_input()
    distance = 0
    c = "r"

    for n in instructions:
        distance += compute_dist(c, n)
        c = n

    print(distance)


def part2():
    instructions = read_input()
    char_list = list(instructions)
    counts = [char_list.count(x) for x in ("r", "o", "y", "g", "b", "v")]
    distance = sum(counts) * 6 - 5
    print(distance)


if __name__ == "__main__":
    print("Part 1:")
    part1()

    print("Part 2:")
    part2()
