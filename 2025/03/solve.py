from pathlib import Path
import numpy as np

script_dir = Path(__file__).resolve().parent


def read_input() -> np.ndarray:
    banks = []

    with open(script_dir / "input.txt", "r") as file:
        for line in file:
            bank = [int(x) for x in list(line.strip())]
            banks.append(bank)

    return np.array(banks)


def combine_digits(digits: list[int]) -> int:
    return int("".join(map(str, digits)))


def compute_largest_joltage(n: int = 2) -> int:
    jolts = 0
    banks = read_input()

    for bank in banks:
        max_idx = -1
        digits = []
        for i in range(n):
            max_idx = np.argmax(bank[max_idx+1:len(bank)-n+i+1]) + max_idx + 1
            digits.append(bank[max_idx])
        bank_jolts = combine_digits(digits)
        jolts += bank_jolts

    return jolts


def part1():
    print(compute_largest_joltage(n=2))

def part2():
    print(compute_largest_joltage(n=12))


if __name__ == "__main__":
    print("Part 1:")
    part1()

    print("Part 2:")
    part2()
