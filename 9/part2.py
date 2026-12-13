from typing import ClassVar, Generic, TypeVar
import os
import sys
from enum import Enum
from typing_extensions import Counter

sys.setrecursionlimit(100000000)

file = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(os.path.abspath(os.path.split(sys.argv[0])[0]), "input.txt")
)


def flatten(array: list[list]) -> list:
    return [i for j in array for i in j]


class States(Enum):
    Closed = 0
    Open = 1
    Unknown = -1


class Cell:
    directions = ("up", "down", "left", "right")

    offsets: ClassVar = {
        "up": (0, -1),
        "down": (0, 1),
        "left": (-1, 0),
        "right": (1, 0),
    }

    opposite: ClassVar = {
        "up": "down",
        "down": "up",
        "left": "right",
        "right": "left",
    }

    connections: ClassVar = {
        "|": ("up", "down"),
        "-": ("left", "right"),
        "F": ("down", "right"),
        "7": ("down", "left"),
        "L": ("up", "right"),
        "J": ("up", "left"),
        "#": (),
    }

    def __init__(self, x, y, cell: str | None = None):
        self.x = x
        self.y = y

        if cell:
            self.cell = cell

            if cell == ".":
                self.states = {d: States.Unknown for d in Cell.directions}
            else:
                self.states = {
                    "up": States(cell in "JL|"),
                    "down": States(cell in "F7|"),
                    "left": States(cell in "J7-"),
                    "right": States(cell in "FL-"),
                }

    def get_print_time(self):
        base_times = {".": 0, "#": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
        return base_times[self.cell] * (1 + self.y + 1000 * self.x)

    def update(self, up, down, left, right):
        previous = self.states.copy()

        neighbors = {
            "up": up.states["down"],
            "down": down.states["up"],
            "left": left.states["right"],
            "right": right.states["left"],
        }

        for d, state in neighbors.items():
            if state == States.Unknown:
                continue

            if self.states[d] == States.Unknown:
                self.states[d] = state

        if self.cell == ".":
            possibilities = self.get_possible()

            if len(possibilities) == 1:
                self.collapse(possibilities.pop())
                return True

        return self.states != previous

    def collapse(self, cell):
        self.cell = cell
        self.states["up"] = States(cell in "JL|")
        self.states["down"] = States(cell in "F7|")
        self.states["left"] = States(cell in "J7-")
        self.states["right"] = States(cell in "FL-")

    def get_possible(self):
        return {
            cell
            for cell, connections in self.connections.items()
            if cell != "#"
            and all(
                state == States.Unknown or state == States(direction in connections)
                for direction, state in self.states.items()
            )
        }

    def pos(self):
        return self.x, self.y

    def __str__(self) -> str:
        return self.cell

    def __repr__(self) -> str:
        representation = f"'{self.cell}' at ({self.x}, {self.y}) with states "
        representation += "".join(
            {States.Unknown: "u", States.Open: "o", States.Closed: "c"}[i]
            for i in [
                self.states["up"],
                self.states["down"],
                self.states["left"],
                self.states["right"],
            ]
        )
        return representation


T = TypeVar("T")


class Groupings(Generic[T]):
    counter = 0

    def __init__(self):
        self.groups: dict[int, list[T]] = {}
        self.nodes: dict[T, int] = {}

    def add(self, item: T):
        if item in self.nodes:
            return

        self.groups[self.counter] = [item]
        self.nodes[item] = self.counter
        self.counter += 1

    def connect(self, left: T, right: T):
        self.add(left)
        self.add(right)

        g1 = self.nodes[left]
        g2 = self.nodes[right]

        if g1 == g2:
            return

        if len(self.groups[g1]) < len(self.groups[g2]):
            g1, g2 = g2, g1

        for item in self.groups[g2]:
            self.nodes[item] = g1

        self.groups[g1].extend(self.groups[g2])
        del self.groups[g2]

    def __getitem__(self, item: T) -> int:
        return self.nodes[item]

    def get_group(self, item: T) -> list[T]:
        return self.groups[self.nodes[item]]

    def connected(self, left: T, right: T) -> bool:
        return self.nodes[left] == self.nodes[right]

    def __repr__(self):
        return str(self.groups.values())


class Map:
    def __init__(self, map: list[list[Cell]]):
        self.map = map
        self.height = len(map)
        self.width = len(map[0])

    def update(self):
        updates = 0
        for y, row in enumerate(self.map):
            for x, cell in enumerate(row):
                assert cell.x == x and cell.y == y
                updates += cell.update(
                    up=self[x, y - 1],
                    down=self[x, y + 1],
                    left=self[x - 1, y],
                    right=self[x + 1, y],
                )
        return updates

    def update_cycles(self):
        updates = 0
        groups = self.get_groups()
        total_cells = len(groups.nodes)

        for cell in flatten(self.map):
            if cell.cell != ".":
                continue

            possibilities = []

            for possible in cell.get_possible():
                connected_groups = {groups[cell]}
                size = len(groups.get_group(cell))
                creates_cycle = False
                valid = True

                for d in Cell.directions:
                    dx, dy = Cell.offsets[d]
                    neighbor = self[cell.x + dx, cell.y + dy]

                    should_open = d in Cell.connections[possible]
                    state = neighbor.states[Cell.opposite[d]]

                    if state != States.Unknown and state != States(should_open):
                        valid = False
                        break

                    if not should_open:
                        continue

                    if neighbor.cell == "#":
                        valid = False
                        break

                    if cell.states[d] == States.Open or state == States.Open:
                        continue

                    group = groups[neighbor]

                    if group in connected_groups:
                        creates_cycle = True
                    else:
                        connected_groups.add(group)
                        size += len(groups.get_group(neighbor))

                if not valid:
                    continue

                if creates_cycle and size != total_cells:
                    continue

                possibilities.append(possible)

            if not possibilities:
                raise ValueError(f"No valid possibilities at {cell.pos()}")

            if len(possibilities) == 1:
                cell.collapse(possibilities[0])
                updates += 1

                for d in Cell.connections[cell.cell]:
                    dx, dy = Cell.offsets[d]
                    groups.connect(cell, self[cell.x + dx, cell.y + dy])

        return updates

    def get_groups(self) -> Groupings[Cell]:
        groups = Groupings[Cell]()
        for node in flatten(self.map):
            if node.cell == "#":
                continue

            groups.add(node)
            for d, state in node.states.items():
                if state != States.Open:
                    continue

                dx, dy = Cell.offsets[d]
                neighbor = self[node.x + dx, node.y + dy]
                if neighbor.cell == "#":
                    continue

                groups.connect(node, neighbor)
        return groups

    def get_print_time(self):
        return sum(cell.get_print_time() for cell in flatten(self.map))

    def __getitem__(self, indices: tuple[int, int]) -> Cell:
        if 0 <= indices[0] < self.width and 0 <= indices[1] < self.height:
            return self.map[indices[1]][indices[0]]
        return Cell(*indices, "#")

    def __iter__(self):
        return iter(self.map)

    def __str__(self):
        unicode = {
            "|": "║",
            "-": "═",
            "7": "╗",
            "J": "╝",
            "F": "╔",
            "L": "╚",
            "#": "#",
            ".": "⋅",
        }

        return "\n".join(
            "".join(unicode.get(str(c), str(c)) for c in row) for row in self
        )


def get_next_cell(current, previous, cell):
    mapping = {
        "|": {(0, -1): (0, 1), (0, 1): (0, -1)},
        "-": {(-1, 0): (1, 0), (1, 0): (-1, 0)},
        "F": {(0, 1): (1, 0), (1, 0): (0, 1)},
        "7": {(0, 1): (-1, 0), (-1, 0): (0, 1)},
        "L": {(0, -1): (1, 0), (1, 0): (0, -1)},
        "J": {(0, -1): (-1, 0), (-1, 0): (0, -1)},
    }

    dx, dy = [p - c for c, p in zip(current, previous)]
    offset = mapping.get(cell, {}).get((dx, dy), (-1, -1))
    if offset == (-1, -1):
        return None
    return tuple(c + o for c, o in zip(current, offset))


def get_loop(map):
    prev = (1, 0)
    current = (0, 0)
    loop = set()
    while current not in loop:
        loop.add(current)
        cell = map[current[1]][current[0]]
        next = get_next_cell(current, prev, cell)
        if next is None:
            break
        prev = current
        current = next
    return loop


map = []
with open(file) as f:
    for y, line in enumerate(f):
        map.append([Cell(x, y, cell) for x, cell in enumerate(line.strip())])

map = Map(map)
while True:
    while map.update():
        pass

    if not map.update_cycles():
        break
print(map)
print(map.get_print_time())
