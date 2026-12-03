from pathlib import Path
import numpy as np
from itertools import combinations

script_dir = Path(__file__).resolve().parent


class Machine:
    def __init__(self, config_str: str):
        self.parse_config_str(config_str)

    def parse_config_str(self, config_str: str):
        blocks = config_str.split()
        goal_state_str = blocks[0]
        buttons_str = blocks[1:-1]
        joltage_str = blocks[-1]

        self.goal_state = np.array(list(goal_state_str[1:-1])) == '#'
        self.num_lights = len(self.goal_state)
        self.buttons = list(list(map(int, b[1:-1].split(','))) for b in buttons_str)

    def min_light_presses(self) -> int:
        combos = []
        for n in range(1, len(self.buttons) + 1):
            combos.extend(combinations(self.buttons, n))

        for combo in combos:
            state = np.zeros_like(self.goal_state, dtype=bool)
            for button in combo:
                state[button] = ~state[button]
            if np.all(state == self.goal_state):
                return len(combo)


def read_input(test: bool) -> list[Machine]:
    machines: list[Machine] = []

    filename = "test_input.txt" if test else "input.txt"
    with open(script_dir / filename, "r") as file:
        for line in file:
            machines.append(Machine(line.strip()))
    return machines


def part1(test: bool = False):
    machines = read_input(test=test)
    button_presses = 0

    for machine in machines:
        button_presses += machine.min_light_presses()

    print(button_presses)


def part2(test: bool = False):
    x = read_input(test=test)


if __name__ == "__main__":
    test = False

    print("Part 1:")
    part1(test=test)

    # print("Part 2:")
    # part2(test=test)
