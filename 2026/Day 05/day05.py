from pathlib import Path; file = Path(__file__); import sys; sys.path.append(file.parents[2].as_posix())  # fmt: skip
from aoc_util.helpers import *
import numpy as np
import re
from pprint import pprint
import itertools

def preprocess_input(input_text: str) -> list[str]:
    buttons = list(re.findall(r"\[([a-zA-Z0-9\/>*-]+)\]", input_text))
    return buttons

def append(x: str, button: str) -> str:
    if x == '0':
        return button
    return x + button

def multiply(x: str, button: str) -> str:
    return str(int(x) * int(button[1:]))

def divide(x: str, button: str) -> str:
    return str(int(x) // int(button[1:]))

def replace(x: str, button: str) -> str:
    A, B = button.split('->')
    return re.sub(A, B, x)

def octal(x: str) -> str:
    return oct(int(x))[2:]

def bksp(x: str) -> str:
    if len(x) == 1:
        x = "0"
    else:
        x = x[:-1]
    return x

def press(x: str, button: str) -> str:
    if button.isdigit():
        y = append(x, button)
    elif '->' in button:
        y = replace(x, button)
    elif button.startswith('*'):
        y = multiply(x, button)
    elif button.startswith('/'):
        y = divide(x, button)
    elif button == 'oct':
        y = octal(x)
    elif button == 'bksp':
        y = bksp(x)

    y = str(int(y))  # Drop leading zeros that a replacement can leave behind.
    if len(y) > 4:
        return x
    return y


def run_sequence(buttons: list[str]) -> int:
    x = "0"
    for button in buttons:
        x = press(x, button)
    return int(x)


def first(buttons: list[str]) -> int:
    sequences = []
    for length in range(1, 4):
        sequences.extend(itertools.product(buttons, repeat=length))

    numbers = {run_sequence(sequence) for sequence in sequences}
    return sum(numbers)


def press_all(numbers: set[str], buttons: list[str]) -> set[str]:
    return {press(x, button) for x in numbers for button in buttons}


def second(buttons: list[str]) -> int:
    numbers = {"0"}
    while True:
        more_numbers = numbers | press_all(numbers, buttons)
        if more_numbers == numbers:
            break
        numbers = more_numbers
    return sum(int(x) for x in numbers)


if __name__ == "__main__":
    original_input = load_input_data(file.parent / "input.txt", day=5, year=2026)
    preprocessed_input = preprocess_input(original_input)
    print("The answer to part 1 is:", first(preprocessed_input))
    print("The answer to part 2 is:", second(preprocessed_input))
