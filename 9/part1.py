import sys
import os

sys.setrecursionlimit(100000000)

file = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(os.path.abspath(os.path.split(sys.argv[0])[0]), "input.txt")
)


def get_neighbors(map, x, y):
    neighbors = []
    for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
        if 0 <= x + dx < len(map[0]) and 0 <= y + dy < len(map):
            neighbors.append(map[y + dy][x + dx])
        else:
            neighbors.append("#")
    return neighbors


def get_possible(map, x, y):
    n_up, n_down, n_left, n_right = get_neighbors(map, x, y)

    blocked = set()
    if n_up in "#JL-":
        blocked.add("up")
    if n_down in "#F7-":
        blocked.add("down")
    if n_left in "#J7|":
        blocked.add("left")
    if n_right in "#FL|":
        blocked.add("right")

    required = set()
    if n_up in "F7|":
        required.add("up")
    if n_down in "JL|":
        required.add("down")
    if n_left in "FL-":
        required.add("left")
    if n_right in "J7-":
        required.add("right")

    if len(blocked) == 4:
        return ["#"]

    impossible = set()
    if any(i in blocked for i in ["up", "down"]) or any(
        i in required for i in ["left", "right"]
    ):
        impossible.add("|")
    if any(i in blocked for i in ["left", "right"]) or any(
        i in required for i in ["up", "down"]
    ):
        impossible.add("-")
    if any(i in blocked for i in ["up", "left"]) or any(
        i in required for i in ["down", "right"]
    ):
        impossible.add("J")
    if any(i in blocked for i in ["up", "right"]) or any(
        i in required for i in ["down", "left"]
    ):
        impossible.add("L")
    if any(i in blocked for i in ["down", "left"]) or any(
        i in required for i in ["up", "right"]
    ):
        impossible.add("7")
    if any(i in blocked for i in ["down", "right"]) or any(
        i in required for i in ["up", "left"]
    ):
        impossible.add("F")

    return [i for i in "-|F7LJ" if i not in impossible]


map = []
with open(file) as f:
    for line in f:
        map.append([i for i in line.strip()])

changes = 1
while changes > 0:
    changes = 0
    for y, row in enumerate(map):
        for x, cell in enumerate(row):
            if cell != ".":
                continue

            possible = get_possible(map, x, y)

            if len(possible) == 1:
                map[y][x] = possible[0]
                changes += 1

print_time = 0
base_times = {".": 0, "#": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
for y, row in enumerate(map):
    for x, cell in enumerate(row):
        print_time += base_times[cell] * (1 + y + 1000 * x)
print(print_time)
