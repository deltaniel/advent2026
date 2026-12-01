import math
from pathlib import Path

script_dir = Path(__file__).resolve().parent


def count_input(reverse: bool = False) -> dict:
    counts = {}
    
    with open(script_dir / "input.txt", "r") as file:
        for line in file:
            n = int(line)

            if n not in counts:
                counts[n] = 1
            else:
                counts[n] += 1

    sorted_counts = sorted(counts.items(), key=lambda item: item[1], reverse=reverse)
    return sorted_counts


def part1():
    counts = count_input(reverse=True)
    product = math.prod(counts[i][0] for i in range(3))
    print(product)


def part2():
    counts = count_input(reverse=False)
    product = math.prod(counts[i][0] for i in range(3))
    print(product)


if __name__ == "__main__":
    print("Part 1:")
    part1()

    print("Part 2:")
    part2()
