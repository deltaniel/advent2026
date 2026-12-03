from pathlib import Path
import numpy as np

script_dir = Path(__file__).resolve().parent


def read_input() -> np.ndarray:
    diagram = []
    with open(script_dir / "input.txt", "r") as file:
        for line in file:
            diagram.append(list(line.strip()))

    diagram = np.array(diagram)
    
    return diagram


def part1():
    diagram = read_input()
    split_counter = 0

    for x, row in enumerate(diagram):
        if x == 0:
            continue
        for y, symb in enumerate(row):
            if diagram[x-1,y] not in ('S', '|'):
                continue
            if symb == '.':
                diagram[x,y] = '|'
            if symb == '^':
                split_counter += 1
                if y > 0 and diagram[x,y-1] == '.':
                    diagram[x,y-1] = '|'
                if y < len(row) - 1 and diagram[x,y+1] == '.':
                    diagram[x,y+1] = '|'

    print(split_counter)


def part2():
    diagram = read_input()
    values = np.zeros_like(diagram, dtype=int)

    for x, row in enumerate(diagram):
        if x == 0:
            continue
        for y, symb in enumerate(row):
            if diagram[x-1,y] not in ('S', '|'):
                continue
            if symb in ('.', '|'):
                diagram[x,y] = '|'
                if diagram[x-1,y] == 'S':
                    values[x,y] = 1
                else:
                    values[x,y] += values[x-1,y]
            if symb == '^':
                if y > 0 and diagram[x,y-1] in ('.', '|'):
                    diagram[x,y-1] = '|'
                    values[x,y-1] += values[x-1,y]
                if y < len(row) - 1 and diagram[x,y+1] in ('.', '|'):
                    diagram[x,y+1] = '|'
                    values[x,y+1] += values[x-1,y]

    timelines = np.sum(values[-1])
    print(timelines)


if __name__ == "__main__":
    print("Part 1:")
    part1()

    print("Part 2:")
    part2()
