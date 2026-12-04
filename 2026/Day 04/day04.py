from pathlib import Path; file = Path(__file__); import sys; sys.path.append(file.parents[2].as_posix())  # fmt: skip
from aoc_util.helpers import *
import numpy as np
import re
from pprint import pprint

def preprocess_input(input_text: str):
    return input_text.splitlines()

def apply_instruction_to_barcode(barcode: str, instruction: str) -> str:
    reconstructed_barcode = ''
    while True:
        reconstructed_barcode += instruction
        if len(reconstructed_barcode) >= len(barcode):
            break
    reconstructed_barcode = reconstructed_barcode[:len(barcode)]

    for b, r in zip(barcode, reconstructed_barcode):
        if b == '?':
            continue
        if b != r:
            raise RuntimeError(f"Barcode {barcode} does not match reconstruction {reconstructed_barcode}.")
    return reconstructed_barcode

def find_smallest_cycle(barcode: str) -> str:
    for length in range(1, len(barcode) + 1):
        cycles = [barcode[i:i + length] for i in range(0, len(barcode), length)]
        instruction = []
        broken = False

        for i in range(length):
            char = "?"
            for cycle in cycles:
                if i >= len(cycle) or cycle[i] == "?":
                    continue
                if char != "?" and cycle[i] != char:
                    broken = True
                    break
                char = cycle[i]
            if broken:
                break
            instruction.append("r" if char == "?" else char)

        if not broken:
            return "".join(instruction)
    return ""

def first(barcodes) -> int:
    return sum([len(find_smallest_cycle(barcode)) for barcode in barcodes])
        


def second(barcodes) -> int:
    barcode = ''.join(barcodes)
    return len(find_smallest_cycle(barcode))

if __name__ == "__main__":
    original_input = load_input_data(file.parent / "input.txt", day=4, year=2026)
    preprocessed_input = preprocess_input(original_input)
    print("The answer to part 1 is:", first(preprocessed_input))
    print("The answer to part 2 is:", second(preprocessed_input))
