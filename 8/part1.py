import sys
import os

sys.setrecursionlimit(100000000)

file = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(os.path.abspath(os.path.split(sys.argv[0])[0]), "input.txt")
)

with open(file) as f:
    seed = f.readline().split(":")[1].strip()
    start = int(f.readline().split(":")[1].strip())
    length = int(f.readline().split(":")[1].strip())

code = seed
i = 0
while len(code) < start + length:
    code += code[i : 2 * i + 1][::-1]
    i += 1

print(code[start - 1 : start - 1 + length])
