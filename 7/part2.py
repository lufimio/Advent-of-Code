import z3
import sys
import os

sys.setrecursionlimit(100000000)

file = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(os.path.abspath(os.path.split(sys.argv[0])[0]), "input.txt")
)


def var(loc):
    if loc not in locations:
        locations[loc] = (z3.Real(loc + "_x"), z3.Real(loc + "_y"))
    return locations[loc]


locations = {}
instructions = []
with open(file) as f:
    for line in f:
        ls = line.strip().split()

        if "at" in line:
            x, y = (int(i) for i in ls[3].split(","))
            vx, vy = var(ls[0])
            instructions.append(vx == x)
            instructions.append(vy == y)
        elif "from" in line:
            vx1, vy1, vx2, vy2 = *var(ls[0]), *var(ls[4])
            dx, dy = (int(i) for i in ls[2].split(","))
            instructions.append(vx1 == vx2 + dx)
            instructions.append(vy1 == vy2 + dy)
        elif "between" in line:
            vx1, vy1, vx2, vy2, vx3, vy3 = *var(ls[0]), *var(ls[3]), *var(ls[5])
            instructions.append(vx1 == (vx2 + vx3) / 2)
            instructions.append(vy1 == (vy2 + vy3) / 2)

s = z3.Solver()
s.add(*instructions)
assert s.check() == z3.sat
m = s.model()
print(f"SHOVEL = ({m[var('SHOVEL')[0]]},{m[var('SHOVEL')[1]]})")
print(f"X = ({m[var('X')[0]]},{m[var('X')[1]]})")
