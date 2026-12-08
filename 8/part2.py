import math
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

start += 100000000000000


def sum_n(x):
    return (x * (x + 1)) // 2


def num_in_group(x):
    if x < len(seed):
        return 0
    return (math.floor(math.sqrt(8 * (x - len(seed)) + 1)) - 1) // 2 + 1


def first_in_group(x):
    if x < len(seed):
        return 0
    return len(seed) + sum_n(num_in_group(x) - 1)


def parent_element(x):
    if x < len(seed):
        return -1
    index_in_group = x - first_in_group(x)
    return 2 * (num_in_group(x) - 1) - index_in_group


def seed_index(x):
    while x >= len(seed):
        x = parent_element(x)
    return x


result = ""
for i in range(start - 1, start + length - 1):
    result += seed[seed_index(i)]

print(result)
