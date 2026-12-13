import itertools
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
            neighbors.append((x + dx, y + dy))
        else:
            neighbors.append(None)
    return neighbors


with open(file) as f:
    maps = f.read().split("\n\n")
    maps = [
        [[cell for cell in row.strip()] for row in map.strip().splitlines()]
        for map in maps
    ]


class Node:
    def __init__(self, x, y, neighbors):
        self.x = x
        self.y = y
        self.connections: dict[str, tuple[int, int] | Node] = {}
        for d, n in zip(["up", "down", "left", "right"], neighbors):
            if n is not None:
                self.connections[d] = n

    def update(self, nodes: dict[tuple[int, int], "Node"]):
        assert [isinstance(n, tuple) for n in self.connections.values()]
        self.connections = {
            d: nodes[n] for d, n in self.connections.items() if n in nodes
        }

    def pos(self) -> tuple[int, int]:
        return self.x, self.y

    def __eq__(self, other):
        return self.pos() == other.pos()

    def __str__(self):
        return f"Node at ({self.x}, {self.y})"

    def __repr__(self):
        return (
            f"({self.x}, {self.y}) - {''.join(i[0] for i in self.connections.keys())}"
        )


class Map:
    def __init__(self, map: list[list[str]]):
        self.map = map
        self.nodes = {}
        self.starts = []
        self.goals = []
        for y, row in enumerate(map):
            for x, cell in enumerate(row):
                if cell in ".@S":
                    self.nodes[(x, y)] = Node(x, y, get_neighbors(map, x, y))
                    if cell == "S":
                        self.goals.append(self.nodes[(x, y)])
                    elif cell == "@":
                        self.starts.append(self.nodes[(x, y)])

        for node in self.nodes.values():
            node.update(self.nodes)

    def str_path(self, path):
        pathstr = ""
        for n1, n2 in itertools.pairwise(path):
            for d, n in n1.connections.items():
                if n == n2:
                    pathstr += d[0].upper()
                    break
        return pathstr

    def get_path_lengths(self):
        length = 0
        for start in self.starts:
            path = self.get_path(start)
            length += len(path) - 1
        return length

    def get_path(self, start: Node):
        visited = {(start.pos())}
        queue = [start]
        parents = {}
        while queue:
            node = queue.pop(0)
            if node in self.goals:
                break

            for edge in node.connections.values():
                if edge.pos() not in visited:
                    visited.add(node.pos())
                    parents[edge.pos()] = node
                    queue.append(edge)

        self.goals.remove(node)
        path = [node]
        while path[-1] != start:
            path.append(parents[path[-1].pos()])

        return path[::-1]

    def __str__(self):
        return "\n".join("".join(cell for cell in row) for row in self.map)


maps = [Map(map) for map in maps]
product = 1
for map in maps:
    product *= map.get_path_lengths()

print(product)
