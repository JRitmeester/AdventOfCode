from pathlib import Path; file = Path(__file__); import sys; sys.path.append(file.parents[2].as_posix())  # fmt: skip
from aoc_util.helpers import *
import numpy as np
import re
from pprint import pprint
from collections import Counter

def preprocess_input(input_text: str):
    return input_text.splitlines()


def first(input_data) -> int:
    most_common_ids = list(map(
        int, [x for x, y in Counter(input_data).most_common()[:3]]
    ))
    return np.prod(most_common_ids)

def second(input_data) -> int:
    least_common_ids = list(map(
            int, [x for x, y in Counter(input_data).most_common()[-3:]]
        ))
    return np.prod(least_common_ids)

if __name__ == "__main__":
    original_input = load_input_data(file.parent / "input.txt", day=1, year=2026)
    preprocessed_input = preprocess_input(original_input)
    print("The answer to part 1 is:", first(preprocessed_input))
    print("The answer to part 2 is:", second(preprocessed_input))
