from pathlib import Path
from tqdm import tqdm

script_dir = Path(__file__).resolve().parent


def str_to_range(s: str) -> range:
    vals = s.split('-')
    if len(vals) != 2:
        raise ValueError
    start, end = tuple(map(int, vals))
    return range(start, end + 1)


def read_input() -> tuple[list[range], list[int]]:
    ranges = []
    ids = []

    with open(script_dir / "input.txt", "r") as file:
        blocks = file.read().strip().split("\n\n")
        ranges = list(map(str_to_range, blocks[0].splitlines()))
        ids = list(map(int, blocks[1].splitlines()))

    return ranges, ids



def part1():
    ranges, ids = read_input()
    fresh_count = 0
    
    for id in tqdm(ids):
        for r in ranges:
            if id in r:
                fresh_count += 1
                break

    print(fresh_count)


def part2():
    ranges, _ = read_input()
    prev_stop = 0
    fresh_count = 0

    sorted_ranges = sorted(ranges, key=lambda r: r.start)

    for r in sorted_ranges:
        if r.stop <= prev_stop:
            continue
        fresh_count += r.stop - r.start
        if r.start < prev_stop:
            fresh_count -= prev_stop - r.start
        prev_stop = r.stop

    print(fresh_count)


if __name__ == "__main__":
    print("Part 1:")
    part1()

    print("Part 2:")
    part2()
