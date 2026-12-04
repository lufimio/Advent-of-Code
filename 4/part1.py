import sys
import os

file = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(os.path.abspath(os.path.split(sys.argv[0])[0]), "input.txt")
)


def get_instruction(barcode: str) -> str:
    for length in range(1, len(barcode) + 1):
        instruction = "?" * length
        for i, color in enumerate(barcode):
            j = i % length
            if color != "?" and instruction[j] != "?" and color != instruction[j]:
                instruction = instruction[:j] + "x" + instruction[j + 1 :]
                break

            if instruction[j] == "?":
                instruction = instruction[:j] + color + instruction[j + 1 :]

        if "x" not in instruction:
            return instruction
    return barcode


with open(file) as f:
    barcodes = [l.strip() for l in f]

total_length = 0
for barcode in barcodes:
    instruction = get_instruction(barcode)
    total_length += len(instruction)
print(total_length)
