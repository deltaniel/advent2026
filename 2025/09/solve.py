from pathlib import Path
import numpy as np

script_dir = Path(__file__).resolve().parent


def read_input(test: bool):
    red_tiles = []

    filename = "test_input.txt" if test else "input.txt"
    with open(script_dir / filename, "r") as file:
        for line in file:
            red_tiles.append(list(map(int, line.strip().split(','))))
    return np.array(red_tiles)


def part1(test: bool = False):
    red_tiles = read_input(test)
    dims = np.abs(red_tiles[:, np.newaxis, :] - red_tiles[np.newaxis, :, :]) + (1, 1)
    areas = np.prod(dims, axis=2)
    print(np.max(areas))


def part2(test: bool = False):
    pass


if __name__ == "__main__":
    test = False

    print("Part 1:")
    part1(test=test)

    print("Part 2:")
    part2(test=test)
