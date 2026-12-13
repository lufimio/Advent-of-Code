import re
import sys
import os

sys.setrecursionlimit(100000000)

file = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(os.path.abspath(os.path.split(sys.argv[0])[0]), "input.txt")
)

instructions = []
with open(file) as f:
    for line in f:
        tokens = line.strip().split()
        assert tokens[0] == "acc" and tokens[1] == "="
        if tokens[3] == "+":
            assert tokens[2] == "acc"
            a = int(tokens[4])
            if "if" in tokens:
                assert tokens[6] == "acc"
                c = int(tokens[8])
                if tokens[7] == ">":
                    instructions.append(lambda x, a=a, c=c: x + a if x > c else x)
                elif tokens[7] == "<":
                    instructions.append(lambda x, a=a, c=c: x + a if x < c else x)
                else:
                    assert False
            else:
                instructions.append(lambda x, a=a: x + a)
        elif tokens[3] == "-":
            assert tokens[4] == "acc"
            s = int(tokens[2])
            if "if" in tokens:
                assert tokens[6] == "acc"
                c = int(tokens[8])
                if tokens[7] == ">":
                    instructions.append(lambda x, s=s, c=c: s - x if x > c else x)
                elif tokens[7] == "<":
                    instructions.append(lambda x, s=s, c=c: s - x if x < c else x)
                else:
                    assert False
            else:
                instructions.append(lambda x, s=s: s - x)

acc = 2026
for instruction in instructions:
    acc = instruction(acc)

print(acc)
