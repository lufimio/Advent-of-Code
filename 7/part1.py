import sys
import os

sys.setrecursionlimit(100000000)

file = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(os.path.abspath(os.path.split(sys.argv[0])[0]), "input.txt")
)


class At:
    def __init__(self, id, x, y):
        self.id = id
        self.x = x
        self.y = y

    def resolve(self, resolved):
        return self.x, self.y

    def dependents(self, resolved):
        return []


class From:
    def __init__(self, id, dx, dy, from_id):
        self.id = id
        self.dx = dx
        self.dy = dy
        self.from_id = from_id

    def resolve(self, resolved):
        if self.from_id in resolved:
            x = self.dx + resolved[self.from_id][0]
            y = self.dy + resolved[self.from_id][1]
            return x, y
        return None

    def dependents(self, resolved):
        deps = []
        if self.from_id not in resolved:
            deps.append(self.from_id)
        return deps


class Between:
    def __init__(self, id, other_1, other_2):
        self.id = id
        self.other_1 = other_1
        self.other_2 = other_2

    def resolve(self, resolved):
        if self.other_1 in resolved and self.other_2 in resolved:
            x1, y1 = resolved[self.other_1]
            x2, y2 = resolved[self.other_2]
            x = (x1 + x2) // 2
            y = (y1 + y2) // 2
            return x, y
        return None

    def dependents(self, resolved):
        deps = []

        if self.other_1 not in resolved:
            deps.append(self.other_1)

        if self.other_2 not in resolved:
            deps.append(self.other_2)

        return deps


instructions = {}
with open(file) as f:
    for line in f:
        ls = line.strip().split()
        if "at" in line:
            instructions[ls[0]] = At(ls[0], *[int(i) for i in ls[3].split(",")])
        elif "from" in line:
            instructions[ls[0]] = From(
                ls[0], *[int(i) for i in ls[2].split(",")], ls[4]
            )
        elif "between" in line:
            instructions[ls[0]] = Between(ls[0], ls[3], ls[5])

resolved = {}
stack = ["SHOVEL"]
while len(stack) > 0:
    item = stack[-1]
    if len(instructions[item].dependents(resolved)) == 0:
        resolved[item] = instructions[item].resolve(resolved)
        stack.remove(item)
    else:
        stack.extend(instructions[item].dependents(resolved))

print(*resolved["SHOVEL"], sep=",")
