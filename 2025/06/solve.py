from pathlib import Path
import numpy as np

script_dir = Path(__file__).resolve().parent


def read_input_part1() -> tuple[np.ndarray, list[str]]:
    vals = []
    ops = []

    with open(script_dir / "input.txt", "r") as file:
        lines = file.read().strip().splitlines()
        ops = lines[-1].split()
        for line in lines[:-1]:
            vals.append(list(map(int, line.split())))

    vals = np.array(vals)

    return vals, ops


def read_input_part2() -> tuple[list[list[int]], list[str]]:
    chars = []
    ops = []

    with open(script_dir / "input.txt", "r") as file:
        lines = file.read().strip().splitlines()
        ops = lines[-1].split()
        for line in lines[:-1]:
            chars.append(list(line))

    chars = np.array(chars).transpose()
    vals = list(int(s.strip() or "-1") for s in (''.join(row) for row in chars))
    grouped_vals = [[]]
    for val in vals:
        if val == -1:
            grouped_vals.append([])
        else:
            grouped_vals[-1].append(val)

    return grouped_vals, ops


def part1():
    vals, ops = read_input_part1()
    total = 0

    total += np.sum(np.sum(vals, axis=0)[np.equal(ops, "+")])
    total += np.sum(np.prod(vals, axis=0)[np.equal(ops, "*")])
    print(total)


def part2():
    grouped_vals, ops = read_input_part2()
    total = 0

    for i, vals in enumerate(grouped_vals):
        if ops[i] == "+":
            total += np.sum(vals)
        elif ops[i] == "*":
            total += np.prod(vals)

    print(total)


if __name__ == "__main__":
    print("Part 1:")
    part1()

    print("Part 2:")
    part2()
