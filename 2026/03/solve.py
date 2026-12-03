from pathlib import Path
import numpy as np

script_dir = Path(__file__).resolve().parent


def read_input() -> np.ndarray:
    forest = []
    with open(script_dir / "input.txt", "r") as file:
        for line in file:
            forest.append(list(line.strip()))
    return np.array(forest)


def part1():
    forest = read_input()
    square_count = 0

    for i in range(forest.shape[0] - 1):
        for j in range(forest.shape[1] - 1):
            if forest[i,j] != '#':
                continue
            for ii in range(i+1, forest.shape[0]):
                if forest[ii,j] != '#':
                    continue
                jj = j + ii - i
                if jj >= forest.shape[1]:
                    continue
                if forest[i,jj] == '#' and forest[ii,jj] == '#':
                    square_count += 1

    print(square_count)


def part2():
    forest = read_input()
    square_count = 0

    for i1 in range(forest.shape[0] - 1):
        for j1 in range(forest.shape[1] - 1):
            if forest[i1,j1] != '#':
                continue
            for i2 in range(i1+1, forest.shape[0]):
                for j2 in range(j1, forest.shape[1]):
                    if forest[i2,j2] != '#':
                        continue
                    i3 = i1 - (j2 - j1)
                    j3 = j1 + (i2 - i1)
                    i4 = i2 - (j2 - j1)
                    j4 = j2 + (i2 - i1)
                    if i3 < 0 or j4 >= forest.shape[1]:
                        continue
                    if forest[i3,j3] == '#' and forest[i4,j4] == '#':
                        square_count += 1

    print(square_count)


if __name__ == "__main__":
    print("Part 1:")
    part1()

    print("Part 2:")
    part2()
