import itertools
import sys
import os
import re

file = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(os.path.abspath(os.path.split(sys.argv[0])[0]), "input.txt")
)

buttons = {"[iden]": lambda x: int(x)}
with open(file) as f:
    for button in f.read().split():
        if button == "[bksp]":
            buttons[button] = lambda x: int(str(x)[:-1] or 0)
        elif button == "[oct]":
            buttons[button] = lambda x: int(oct(x)[2:])
        elif "->" in button:
            n1, n2 = button[1:-1].split("->")
            buttons[button] = lambda x, n1=n1, n2=n2: int(str(x).replace(n1, n2))
        elif "/" in button:
            n = int(button[2:-1])
            buttons[button] = lambda x, n=n: x // n
        elif "*" in button:
            n = int(button[2:-1])
            buttons[button] = lambda x, n=n: x * n
        else:
            n = button[1:-1]
            buttons[button] = lambda x, n=n: int(str(x) + n)

unique_values = {}
for instructions in itertools.product(buttons.items(), repeat=3):
    x = 0
    for _, button in instructions:
        x = button(x)
    unique_values[x] = [i[0] for i in instructions]

print(sum(unique_values.keys()))
