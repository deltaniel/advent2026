from pathlib import Path
import numpy as np
from shapely import within
from shapely.geometry import Polygon

script_dir = Path(__file__).resolve().parent


def read_input(test: bool):
    red_tiles = []

    filename = "test_input.txt" if test else "input.txt"
    with open(script_dir / filename, "r") as file:
        for line in file:
            red_tiles.append(list(map(int, line.strip().split(','))))
    return np.array(red_tiles)


def part1(test: bool = False):
    red_tiles = read_input(test)
    dims = np.abs(red_tiles[:, np.newaxis, :] - red_tiles[np.newaxis, :, :]) + (1, 1)
    areas = np.prod(dims, axis=2)
    print(np.max(areas))


def part2(test: bool = False):
    red_tiles = read_input(test)
    dims = np.abs(red_tiles[:, np.newaxis, :] - red_tiles[np.newaxis, :, :]) + (1, 1)
    areas = np.prod(dims, axis=2)
    flat_idx = np.argsort(areas, axis=None, descending=True)
    x, y = np.unravel_index(flat_idx, areas.shape)
    red_tile_corners = list(zip(x, y))

    border = Polygon(red_tiles)

    for corners in red_tile_corners:
        pt1 = red_tiles[corners[0]]
        pt2 = red_tiles[corners[1]]
        rect = Polygon([pt1, (pt1[0], pt2[1]), pt2, (pt2[0], pt1[1])])
        if within(rect, border):
            print(np.prod(np.abs(pt2 - pt1) + (1, 1)))
            break


if __name__ == "__main__":
    test = False

    print("Part 1:")
    part1(test=test)

    print("Part 2:")
    part2(test=test)
