import itertools
import sys
import os

file = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(os.path.abspath(os.path.split(sys.argv[0])[0]), "input.txt")
)

trees = []
with open(file) as f:
    for i, line in enumerate(f):
        for j, pos in enumerate(line):
            if pos == "#":
                trees.append((i, j))

square_count = 0
for t1, t2 in itertools.combinations(trees, 2):
    if (
        (t1[0], t2[1]) in trees
        and (t2[0], t1[1]) in trees
        and abs(t1[1] - t2[1]) == abs(t1[0] - t2[0])
    ):
        square_count += 1
        print(t1[0], t1[1], t2[0], t2[1])

# double counting bc either diagonal works
square_count /= 2

print(square_count)
