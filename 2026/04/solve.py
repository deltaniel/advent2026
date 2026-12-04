from pathlib import Path

script_dir = Path(__file__).resolve().parent


def read_input_part1(test: bool) -> list[str]:
    barcodes = []
    filename = "test_input1.txt" if test else "input.txt"
    with open(script_dir / filename, "r") as file:
        for line in file:
            barcodes.append(line.strip())
    return barcodes


def read_input_part2(test: bool) -> str:
    filename = "test_input2.txt" if test else "input.txt"
    with open(script_dir / filename, "r") as file:
        barcode = "".join(file.read().strip().splitlines())
    return barcode


def check_pattern_length(barcode: str, length: int) -> bool:
    if length > len(barcode):
        return False

    pattern = barcode[:length]
    while True:
        barcode = barcode[length:]
        for i in range(length):
            if i >= len(barcode):
                return True
            elif pattern[i] == barcode[i] == '?':
                continue
            elif pattern[i] == '?':
                pattern = pattern[:i] + barcode[i] + pattern[i+1:]
                continue
            elif barcode[i] == '?':
                continue
            elif barcode[i] != pattern[i]:
                return False


def part1(test: bool = False):
    barcodes = read_input_part1(test=test)
    total = 0

    for barcode in barcodes:
        for n in range(1, len(barcode) + 1):
            if n == len(barcode) or check_pattern_length(barcode, n):
                total += n
                break
    print(total)


def part2(test: bool = False):
    barcode = read_input_part2(test=test)
    for n in range(1, len(barcode) + 1):
        if n == len(barcode) or check_pattern_length(barcode, n):
            print(n)
            break


if __name__ == "__main__":
    test = False

    print("Part 1:")
    part1(test=test)

    print("Part 2:")
    part2(test=test)
