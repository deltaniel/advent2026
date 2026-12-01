from pathlib import Path
import numpy as np
from scipy.signal import convolve2d

script_dir = Path(__file__).resolve().parent


def read_input() -> np.ndarray:
    grid = []

    with open(script_dir / "input.txt", "r") as file:
        for line in file:
            row = [1 if x == "@" else 0 for x in list(line.strip())]
            grid.append(row)

    return np.array(grid)


def mark_rolls(grid: np.ndarray) -> np.ndarray:
    kernel = np.array([
            [1, 1, 1],
            [1, 0, 1],
            [1, 1, 1]
        ])
    
    adj = convolve2d(grid, kernel, mode="same")
    accessible = grid & (adj < 4)
    return accessible


def part1():
    grid = read_input()
    accessible = mark_rolls(grid)
    
    accessible_count = np.sum(accessible)
    print(accessible_count)


def part2():
    grid = read_input()
    removed_sum = 0
    while True:
        accessible = mark_rolls(grid)
        accessible_count = np.sum(accessible)
        if accessible_count == 0:
            break
        removed_sum += accessible_count
        grid -= accessible

    print(removed_sum)


if __name__ == "__main__":
    print("Part 1:")
    part1()

    print("Part 2:")
    part2()
