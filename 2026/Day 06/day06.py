from pathlib import Path; file = Path(__file__); import sys; sys.path.append(file.parents[2].as_posix())  # fmt: skip
from aoc_util.helpers import *
import numpy as np
import re
from pprint import pprint
import networkx as nx
import matplotlib.pyplot as plt

def preprocess_input(input_text: str) -> list[tuple[int, list[int]]]:
    connections = []
    for line in input_text.splitlines():
        numbers = list(map(int, re.findall(r'\d+', line)))
        from_, to_ = numbers[0], numbers[1:]
        connections.append((from_, to_))
    return connections


def grid_positions(G):
    # Find corners of the grid
    corners = [node for node, degree in G.degree() if degree == 2]

    # Measure shortest distances from the first corner to every node.
    distances = nx.single_source_shortest_path_length(G, corners[0])

    # The nearest other corner is adjacent, and its distance is the side length.
    adjacent = min(corners[1:], key=lambda node: distances[node])
    side_length = distances[adjacent]
    
    # Measure distances from the adjacent corner as well.
    other_distances = nx.single_source_shortest_path_length(G, adjacent)
    positions = {}
    for node in G:
        # The difference and sum of the distances give x and y.
        x = (distances[node] - other_distances[node] + side_length) // 2
        y = (distances[node] + other_distances[node] - side_length) // 2
        positions[node] = (x, y)

    return positions


def reflect_positions(positions):
    return {node: (-x, y) for node, (x, y) in positions.items()}


def rotate_positions(positions):
    return {node: (-y, x) for node, (x, y) in positions.items()}


def align_positions(positions, fixed_positions):
    offset_x = fixed_positions[1][0] - positions[1][0]
    offset_y = fixed_positions[1][1] - positions[1][1]
    return {
        node: (x + offset_x, y + offset_y)
        for node, (x, y) in positions.items()
    }


def matches_fixed_positions(positions, fixed_positions):
    return all(positions[node] == point for node, point in fixed_positions.items())


def draw_grid(connections, fixed_positions=None):
    G = nx.Graph()
    for from_, to_ in connections:
        for t in to_:
            G.add_edge(from_, t)
    plt.figure(figsize=(10, 10))
    middle = nx.center(G)[0]

    positions = grid_positions(G)
    if fixed_positions is not None:
        # Try both reflections and all four quarter-turns.
        for reflected in (False, True):
            rotated = reflect_positions(positions) if reflected else positions
            for _ in range(4):
                oriented = align_positions(rotated, fixed_positions)
                if matches_fixed_positions(oriented, fixed_positions):
                    positions = oriented
                    break
                rotated = rotate_positions(rotated)
            else:
                continue
            break
        else:
            raise ValueError("Fixed positions do not match the grid")
    nx.draw(
        G,
        pos=positions,
        node_size=8,
        with_labels=False,
    )
    plt.axis("equal")
    plt.show()
    return middle, positions


def first(connections: list[tuple[int, list[int]]]) -> int:
    middle, _ = draw_grid(connections)
    return middle


def second(connections: list[tuple[int, list[int]]]) -> str:
    fixed_positions = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    _, positions = draw_grid(connections, fixed_positions)
    x, y = positions[2026]
    return f"{x},{y}"


if __name__ == "__main__":
    original_input = load_input_data(file.parent / "input.txt", day=6, year=2026)
    preprocessed_input = preprocess_input(original_input)
    print("The answer to part 1 is:", first(preprocessed_input))
    print("The answer to part 2 is:", second(preprocessed_input))
