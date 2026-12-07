from pathlib import Path; file = Path(__file__); import sys; sys.path.append(file.parents[2].as_posix())  # fmt: skip
from aoc_util.helpers import *
import numpy as np
import re
from pprint import pprint
from collections import Counter

class RelativePosition:

    def __init__(
        self,
        node: str,
        B: str,
        position: tuple[int, int]
    ):
        self.node = node
        self.B = B
        self.position = np.array(position, dtype=int)

    def __repr__(self):
        return f"RelativePosition({self.node}, {self.B}, {self.position})"

    def related_nodes(self):
        return [self.B]

class AbsolutePosition:
    def __init__(self, node: str, position: tuple[int, int]):
        self.node = node
        self.position = np.array(position, dtype=int)

    def __repr__(self):
        return f"AbsolutePosition({self.node}, {self.position})"

    def related_nodes(self):
        return []

class Between:
    def __init__(self, node: str, B: str, C: str):
        self.node = node
        self.B = B
        self.C = C

    def __repr__(self):
        return f"Between({self.node}, {self.B}, {self.C})"

    def related_nodes(self):
        return [self.B, self.C]

def get_definition_of(node: str, items):
    return [item for item in items if item.node == node]


def get_relation_of(node: str, items):
    matches = []
    for item in items:
        if node in item.related_nodes():
            matches.append(item)
    return matches

def preprocess_input(input_text: str):
    items = []
    for line in input_text.splitlines():
        if "is at" in line:  # Absolute position, A is at 10606,13707
            parts = re.findall(r"([A-Z]+) is at ([+-]?\d+),([+-]?\d+)", line)[0]
            p = tuple(map(int, parts[1:]))
            items.append(AbsolutePosition(parts[0], p))

        elif "is between" in line:  # Halfway between, SHOVEL is between F and C
            parts = re.findall(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line)[0]
            items.append(Between(parts[0], parts[1], parts[2]))

        elif "is" in line:  # Relative position, C is -91,+60 from D
            parts = re.findall(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)", line)[0]
            p = tuple(map(int, parts[1:3]))
            items.append(RelativePosition(parts[0], parts[-1], p))

    order = {AbsolutePosition: 1, RelativePosition: 2, Between: 3}
    items = sorted(items, key=lambda item: order[type(item)])

    return items


def solve_position(items, target) -> str:
    # Remember how to calculate a node from other nodes.
    expressions = {}

    def substitute(coefficients, offset):
        # Replace nodes with their saved calculations, one at a time.
        if not coefficients or min(coefficients) not in expressions:
            return offset
        node = min(coefficients)
        factor = coefficients.pop(node)
        other_nodes, other_offset = expressions[node]
        for name, value in other_nodes.items():
            # Combine matching nodes and remove them when they cancel out.
            coefficients[name] = coefficients.get(name, 0) + factor * value
            if not coefficients[name]:
                del coefficients[name]
        return substitute(coefficients, offset + factor * other_offset)

    for item in items:
        # Move every part of the instruction to the left, so it equals zero.
        coefficients = {item.node: 1}
        offset = np.zeros(2)
        if isinstance(item, AbsolutePosition):
            # If A is at P, then A - P = 0.
            offset = -item.position
        elif isinstance(item, RelativePosition):
            # If A is P from B, then A - B - P = 0.
            coefficients[item.B] = coefficients.get(item.B, 0) - 1
            offset = -item.position
        else:
            # If A is halfway between B and C, then A - B/2 - C/2 = 0.
            for node in item.related_nodes():
                coefficients[node] = coefficients.get(node, 0) - 0.5

        coefficients = {node: value for node, value in coefficients.items() if value}
        offset = substitute(coefficients, offset)
        if coefficients:
            # Rearrange the calculation to use it to find this node later.
            node = min(coefficients)
            factor = coefficients.pop(node)
            expressions[node] = (
                {name: -value / factor for name, value in coefficients.items()},
                -offset / factor,
            )

    # Replace the target and its dependencies until only coordinates remain.
    coefficients = {target: 1}
    position = substitute(coefficients, np.zeros(2))
    if coefficients:
        # Some node positions are still unknown.
        return None

    x, y = position
    return f"{x:g},{y:g}"


def first(items) -> str:
    return solve_position(items, "SHOVEL")


def second(items) -> str:
    return solve_position(items, "X")

if __name__ == "__main__":
    original_input = load_input_data(file.parent / "input.txt", day=7, year=2026)
    preprocessed_input = preprocess_input(original_input)
    print("The answer to part 1 is:", first(preprocessed_input))
    print("The answer to part 2 is:", second(preprocessed_input))
