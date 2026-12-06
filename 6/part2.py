from collections import defaultdict
import numpy as np
import sys
import os

sys.setrecursionlimit(100000000)

file = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(os.path.abspath(os.path.split(sys.argv[0])[0]), "input.txt")
)

input = defaultdict(lambda: set())
with open(file) as f:
    for line in f:
        node, nodecount = line.split("-")
        input[int(node)] = {int(i) for i in nodecount.split(",")}


connections = input.copy()
for n1, conns in input.items():
    for n2 in conns:
        connections[n2].add(n1)

corners = [node for node, conns in connections.items() if len(conns) == 2]
edges = [node for node, conns in connections.items() if len(conns) == 3]
center = [node for node, conns in connections.items() if len(conns) == 4]

sides = []
for node in edges:
    c1, c2, c3 = connections[node]
    merges = []
    for i, side in enumerate(sides):
        if any(c in side for c in (c1, c2, c3)):
            merges.append(i)

    if len(merges) == 0:
        sides.append([node])
    elif len(merges) == 1:
        sides[merges[0]].append(node)
    else:
        sides[merges[0]].extend(sides[merges[1]])
        sides[merges[0]].append(node)
        del sides[merges[1]]


def get_side(corner, sides) -> list[int]:
    for i, side in enumerate(sides):
        if any(c in side for c in connections[corner]):
            return side
    return []


def get_corner(side, corners) -> int:
    for node in side:
        for corner in corners:
            if corner in connections[node]:
                return corner
    return -1


top_left = corners[0]
corners.remove(top_left)

top = get_side(top_left, sides)
sides.remove(top)

left = get_side(top_left, sides)
sides.remove(left)

top_right = get_corner(top, corners)
corners.remove(top_right)

right = get_side(top_right, sides)
sides.remove(right)

bottom_left = get_corner(left, corners)
corners.remove(bottom_left)

bottom = get_side(bottom_left, sides)
sides.remove(bottom)

bottom_right = get_corner(right, corners)
corners.remove(bottom_right)

assert len(sides) == 0
assert len(corners) == 0


def sort_side(start: int, side: list[int], end: int) -> list[int]:
    sorted_side = [start]

    while len(side) > 0:
        for conn in connections[sorted_side[-1]]:
            if conn in side and conn not in sorted_side:
                sorted_side.append(conn)
                side.remove(conn)

    assert end in connections[sorted_side[-1]]
    sorted_side.append(end)

    return sorted_side


top = sort_side(top_left, top, top_right)
left = sort_side(top_left, left, bottom_left)
right = sort_side(top_right, right, bottom_right)
bottom = sort_side(bottom_left, bottom, bottom_right)

assert len(left) == len(right)
assert len(top) == len(bottom)


def get_neighbors(grid, x, y):
    neighbors = []
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        if (
            0 <= x + dx < len(grid[0])
            and 0 <= y + dy < len(grid)
            and grid[y + dy][x + dx] != -1
        ):
            neighbors.append(grid[y + dy][x + dx])

    return neighbors


def get_cell(x, y, candidates):
    for candidate in candidates:
        if all(c in connections[candidate] for c in get_neighbors(grid, x, y)):
            return candidate
    return -1


grid = [[-1 for i in range(len(top))] for i in range(len(left))]
size = (len(grid[0]), len(grid))

grid[0] = top
grid[-1] = bottom
for y in range(size[1]):
    grid[y][0] = left[y]
    grid[y][-1] = right[y]


for y, row in enumerate(grid):
    for x, cell in enumerate(row):
        if cell == -1:
            cell = get_cell(x, y, center)
            assert cell in center
            center.remove(cell)
            grid[y][x] = cell


grid = np.array(grid).T

# hardcoded, ik its bad but i got lazy
grid = np.fliplr(grid)
grid = np.rot90(grid, 1)
ox, oy = 20, 26

x1, y1 = np.argwhere(grid == 1)[0]
x2, y2 = np.argwhere(grid == 2)[0]
x3, y3 = np.argwhere(grid == 3)[0]

assert x1 + ox == 47
assert y1 + oy == 30
assert x2 + ox == 29
assert y2 + oy == 59
assert x3 + ox == 56
assert y3 + oy == 35

x2026, y2026 = np.argwhere(grid == 2026)[0]
print((int(x2026) + ox, int(y2026) + oy))
