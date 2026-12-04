from pathlib import Path; file = Path(__file__); import sys; sys.path.append(file.parents[2].as_posix())  # fmt: skip
from aoc_util.helpers import *
import numpy as np
import re
from pprint import pprint
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from matplotlib.patches import Rectangle

def preprocess_input(input_text: str):
    return create_numpy_grid(input_text) == '#'

def show_forest(grid: np.ndarray) -> Axes:
    # _, ax = plt.subplots()
    # ax.imshow(grid)
    # return ax
    pass

def first(forest) -> int:
    ax = show_forest(forest)
    trees = np.argwhere(forest) # [(row_id, col_id), ...]

    print(trees)
    squares = 0
    for i, (this_y, this_x) in enumerate(trees):
        for (that_y, that_x) in trees[i + 1:]:
            # Use the top-left and bottom-right diagonal exactly once.
            dx = that_x - this_x
            dy = that_y - this_y

            # Prevent reflections from counting squares double
            if dx <= 0 or dy != dx:
                continue

            # Check other two corners
            if not (forest[this_y, that_x] and forest[that_y, this_x]):
                continue

            squares += 1
    plt.show()
    return squares

@print_timing
def second(forest) -> int:
    trees = np.argwhere(forest)
    rows = forest.shape[0]
    squares = 0
    for i, (this_y, this_x) in enumerate(trees[:-1]):
        that_y, that_x = trees[i + 1:].T
        dx = that_x - this_x
        dy = that_y - this_y

        # Rotate (dx, dy) by 90 degrees to find the other two corners.
        third_y = this_y + dx
        third_x = this_x - dy
        fourth_y = that_y + dx
        fourth_x = that_x - dy

        # A rightward side counts the square once. Its new corners extend left and down.
        rightward = dx > 0
        in_bounds = (third_x >= 0) & (fourth_y < rows)
        candidates = rightward & in_bounds

        # Check both corners in the grid, as in first().
        third_is_tree = forest[third_y[candidates], third_x[candidates]]
        fourth_is_tree = forest[fourth_y[candidates], fourth_x[candidates]]
        for third_exists, fourth_exists in zip(third_is_tree, fourth_is_tree):
            if third_exists and fourth_exists:
                squares += 1
    return squares



if __name__ == "__main__":
    original_input = load_input_data(file.parent / "input.txt", day=3, year=2026)
    preprocessed_input = preprocess_input(original_input)
    print("The answer to part 1 is:", first(preprocessed_input))
    print("The answer to part 2 is:", second(preprocessed_input))
    plt.show(block=True)
