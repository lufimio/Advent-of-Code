import sys
import os

file = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(os.path.abspath(os.path.split(sys.argv[0])[0]), "input.txt")
)

cycle = "roygbv"

with open(file, "r") as f:
    program = f.read().strip()

program = sorted(program, key=lambda x: "rvbgyo".index(x))

total_distance = 0
current = "r"
for instruction in program:
    distance = (cycle.index(instruction) - cycle.index(current)) % len(cycle)
    total_distance += len(cycle) if distance == 0 else distance
    current = instruction

print(total_distance)
