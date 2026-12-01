from pathlib import Path
from typing import Literal

script_dir = Path(__file__).resolve().parent


def read_input() -> list[range]:
    ranges = []

    with open(script_dir / "input.txt", "r") as file:
        for line in file:
            ranges_str = line.split(",")
            for range_str in ranges_str:
                ends = range_str.split("-")
                if len(ends) != 2:
                    raise ValueError
                start = int(ends[0])
                end = int(ends[1])
                ranges.append(range(start, end + 1))

    return ranges


def is_valid_part1(id: int) -> bool:
    id = str(id)
    if len(id) % 2 != 0:
        return True
    h = len(id) // 2
    if id[:h] == id[h:]:
        return False
    return True


def is_valid_part2(id: int) -> bool:
    id = str(id)
    for n in range(1, len(id) // 2 + 1):
        if len(id) % n != 0:
            continue
        seq = id[:n]
        for i in range(len(id) // n - 1):
            if id[(i+1)*n:(i+2)*n] != seq:
                break
            if i == len(id) // n - 2:
                return False
    return True


def main(is_valid_func: callable):
    id_sum = 0
    ranges = read_input()
    for r in ranges:
        for id in r:
            if not is_valid_func(id):
                id_sum += id
    print(id_sum)


if __name__ == "__main__":
    print("Part 1:")
    main(is_valid_part1)

    print("Part 2:")
    main(is_valid_part2)
