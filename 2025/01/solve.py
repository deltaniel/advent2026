from pathlib import Path
from typing import Literal

script_dir = Path(__file__).resolve().parent


class Dial:
    def __init__(self):
        self.pos = 50
        self.prev_pos = None
        self.zero_count = 0
        self.zero_clicks = 0

    def normalize(self):
        if self.pos < 0 and self.prev_pos == 0:
            self.zero_clicks -= 1
        while self.pos < 0:
            self.pos += 100
            self.zero_clicks += 1
        while self.pos > 99:
            self.pos -= 100
            if self.pos != 0:
                self.zero_clicks += 1

    def check_zero(self):
        if self.pos == 0:
            self.zero_count += 1
            self.zero_clicks += 1

    def rotate(self, steps: int, dir: Literal["L", "R"]):
        steps = abs(steps)
        if dir not in ("L", "R"):
            raise ValueError
        self.prev_pos = self.pos
        steps = -steps if dir is "L" else steps
        self.pos += steps
        self.normalize()
        self.check_zero()
    

def main():
    dial = Dial()

    with open(script_dir / "input.txt", "r") as file:
        for line in file:
            dir = line[0]
            steps = int(line[1:])
            dial.rotate(steps, dir)

    print("Part 1:")
    print(dial.zero_count)

    print("Part 2:")
    print(dial.zero_clicks)

if __name__ == "__main__":
    main()
