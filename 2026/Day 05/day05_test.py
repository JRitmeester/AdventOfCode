import os
import sys
from pathlib import Path

import pytest

# Add the repository root the sys.path in order to import the helper modules.
file = Path(__file__)
REPO_ROOT = next(
    (parent for parent in file.parents if parent.name == "AdventOfCode"),
    None,
)
sys.path.append(REPO_ROOT.as_posix())
import day05 as day

from aoc_util.helpers import load_input_data


def test_append():
    assert day.append("0", "9") == "9"
    assert day.append("12", "9") == "129"


def test_multiply():
    assert day.multiply("12", "*9") == "108"


def test_divide():
    assert day.divide("19", "/2") == "9"
    assert day.divide("1", "/2") == "0"


def test_replace():
    assert day.replace("121", "1->9") == "929"
    assert day.replace("234", "1->9") == "234"


def test_octal():
    assert day.octal("64") == "100"
    assert day.octal("0") == "0"


def test_bksp():
    assert day.bksp("123") == "12"
    assert day.bksp("9") == "0"


@pytest.fixture(
    params=[("example_input.txt", "first"), ("example_input_2.txt", "second")]
)
def preprocessed_input(request):
    input_file_name, part = request.param
    if not (file.parent / "example_input_2.txt").exists():
        input_file_name = "example_input.txt"

    input = load_input_data(file.parent / input_file_name, day=5, year=2026)
    return day.preprocess_input(input), part


def test_solution(preprocessed_input):
    data, part = preprocessed_input
    if part == "first":
        result = day.first(data)
        assert result == 4268
    else:
        result = day.second(data)
        assert result == 35332647


if __name__ == "__main__":
    os.system(f'pytest "{file}" -s')
