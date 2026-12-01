from collections import Counter
import itertools
import sys
import os

file = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(os.path.abspath(os.path.split(sys.argv[0])[0]), "input.txt")
)

with open(file, "r") as f:
    numbers = Counter(int(i) for i in f)

common = [i[0] for i in sorted(numbers.items(), key=lambda a: a[1])][:3]
print(common[0] * common[1] * common[2])
