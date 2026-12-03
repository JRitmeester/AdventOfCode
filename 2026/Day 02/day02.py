from pathlib import Path; file = Path(__file__); import sys; sys.path.append(file.parents[2].as_posix())  # fmt: skip
from aoc_util.helpers import *
import numpy as np
import re
from pprint import pprint
from collections import Counter

RAINBOW = ['r', 'o', 'y', 'g', 'b', 'v']


def preprocess_input(input_text: str):
    return input_text

def first(input_data, start: str = 'r') -> int:
    start_index = RAINBOW.index(start)
    cycle = RAINBOW[start_index:] + RAINBOW[:start_index]
    waypoint_map = ''.join(cycle * (len(input_data) + 1))
    distance = 0
    for next_waypoint_char in input_data:

        # Find index of next character matches that
        next_index = waypoint_map[1:].index(next_waypoint_char) + 1

        # Add movement to total distance
        distance += next_index

        # Remove part of map already passed, also remove current position
        waypoint_map = waypoint_map[next_index:]

    return distance


def second(input_data, start: str = 'r') -> int:
    # Walk backward through the color order, wrapping at red.
    start_index = RAINBOW.index(start)
    order = RAINBOW[start_index::-1] + RAINBOW[:start_index:-1]
    counts = Counter(input_data)
    new_instructions = ''.join(char * counts[char] for char in order)
    return first(new_instructions, start)


if __name__ == "__main__":
    original_input = load_input_data(file.parent / "input.txt", day=2, year=2026)
    preprocessed_input = preprocess_input(original_input)
    print("The answer to part 1 is:", first(preprocessed_input))
    print("The answer to part 2 is:", second(preprocessed_input))
