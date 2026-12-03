from pathlib import Path
import numpy as np
from scipy.spatial import KDTree
import itertools

script_dir = Path(__file__).resolve().parent


def read_input(test: bool) -> np.ndarray:
    pts = []
    filename = "test_input.txt" if test else "input.txt"
    with open(script_dir / filename, "r") as file:
        for line in file:
            pts.append(tuple(map(int, line.strip().split(','))))
    return np.array(pts)


def part1(max_connections: int, test: bool = False):
    pts = read_input(test=test)
    tree = KDTree(pts)
    connections = []
    circuits: list[set] = []

    idx = list(range(len(pts)))
    dists, neighbor_idx = tree.query(pts, k=len(pts))
    pairs = itertools.chain.from_iterable(zip(idx, map(int, neighbor_idx[:,i]), map(float, dists[:,i])) for i in range(1, len(pts)))
    sorted_pairs = sorted(pairs, key=lambda x: x[2])

    for pair in sorted_pairs:
        a, b, _ = pair

        if (b, a) in connections:
            continue
        connections.append((a, b))
      
        a_circuit = next((c for c in circuits if a in c), None)
        b_circuit = next((c for c in circuits if b in c), None)
        if a_circuit is None and b_circuit is None:
            circuits.append({a, b})
        elif a_circuit == b_circuit:
            continue
        elif a_circuit is not None and b_circuit is None:
            a_circuit.add(b)
        elif a_circuit is None and b_circuit is not None:
            b_circuit.add(a)
        else:
            a_circuit |= b_circuit
            circuits.remove(b_circuit)

        if len(connections) >= max_connections:
            break

    sorted_circuit_lengths = sorted([len(c) for c in circuits], reverse=True)
    prod = np.prod(sorted_circuit_lengths[:3])
    print(prod)


def part2(test: bool = False):
    pts = read_input(test=test)
    tree = KDTree(pts)
    connections = []
    circuits: list[set] = []

    idx = list(range(len(pts)))
    dists, neighbor_idx = tree.query(pts, k=len(pts))
    pairs = itertools.chain.from_iterable(zip(idx, map(int, neighbor_idx[:,i]), map(float, dists[:,i])) for i in range(1, len(pts)))
    sorted_pairs = sorted(pairs, key=lambda x: x[2])

    for pair in sorted_pairs:
        a, b, _ = pair

        if (b, a) in connections:
            continue
        connections.append((a, b))
        
        a_circuit = next((c for c in circuits if a in c), None)
        b_circuit = next((c for c in circuits if b in c), None)
        if a_circuit is None and b_circuit is None:
            circuits.append({a, b})
        elif a_circuit == b_circuit:
            continue
        elif a_circuit is not None and b_circuit is None:
            a_circuit.add(b)
        elif a_circuit is None and b_circuit is not None:
            b_circuit.add(a)
        else:
            a_circuit |= b_circuit
            circuits.remove(b_circuit)

        if len(circuits) == 1 and len(circuits[0]) == len(pts):
            a_x = pts[a][0]
            b_x = pts[b][0]
            print(a_x * b_x)
            return


if __name__ == "__main__":
    test = False
    max_connections = 10 if test else 1000

    print("Part 1:")
    part1(max_connections=max_connections, test=test)

    print("Part 2:")
    part2(test=test)
