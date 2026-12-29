import itertools
import sys
import os

sys.setrecursionlimit(100000000)

file = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(os.path.abspath(os.path.split(sys.argv[0])[0]), "input.txt")
)

directions = ["up", "down", "left", "right"]


def get_neighbors(map, x, y):
    neighbors = {}
    for d, (dx, dy) in zip(directions, [(0, -1), (0, 1), (-1, 0), (1, 0)]):
        if 0 <= x + dx < len(map[0]) and 0 <= y + dy < len(map):
            neighbors[d] = (x + dx, y + dy)
        else:
            neighbors[d] = None
    return neighbors


maps: dict[str, tuple[list[list[str]], list[list[str]]]] = {}
with open(file) as f:
    current_map = ""
    recursive_map: list[list[str]] = []
    mundane_map: list[list[str]] = []
    map_type = "recursive"
    for line in f:
        line = line.strip()
        if "Room" in line:
            if current_map:
                maps[current_map] = (
                    [i[:] for i in recursive_map],
                    [i[:] for i in mundane_map],
                )
            current_map = line[6]
            map_type = "mundane"
        else:
            if line and map_type == "recursive":
                recursive_map.append([i for i in line])
            elif line and map_type == "mundane":
                mundane_map.append([i for i in line])
            elif not line and map_type == "recursive":
                map_type = "mundane"
            elif not line and map_type == "mundane":
                map_type = "recursive"


class MundaneCell:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def update_edges(
        self,
        neighbors: dict[str, tuple[int, int]],
        cells: dict[tuple[int, int], "MundaneCell"],
    ):
        self.edges = {
            d: (cells[p], 1) for d, p in neighbors if p is not None and p in cells
        }

    def __repr__(self) -> str:
        return f"Cell({self.x}, {self.y})"


class MundaneMap:
    def __init__(self, map: list[list[str]]):
        self.cells = {
            (x, y): MundaneCell(x, y)
            for y, row in enumerate(map)
            for x, cell in enumerate(row)
            if cell == "."
        }

        for (x, y), cell in self.cells.items():
            cell.update_edges(get_neighbors(map, x, y), self.cells)

    def get_path(self, start: MundaneCell, end: list[MundaneCell]):
        pass
