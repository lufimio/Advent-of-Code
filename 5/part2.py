import sys
import os

sys.setrecursionlimit(100000000)

file = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(os.path.abspath(os.path.split(sys.argv[0])[0]), "input.txt")
)

buttons = {}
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


def get_unique_numbers(x: int = 0, unique_numbers: set[int] | None = None) -> set[int]:
    if unique_numbers is None:
        unique_numbers = set()

    failed = 0
    for button in buttons.values():
        new_x = button(x)
        if len(str(new_x)) > 4 or new_x in unique_numbers:
            failed += 1
        else:
            unique_numbers.add(new_x)
            unique_numbers.update(get_unique_numbers(new_x, unique_numbers))
    return unique_numbers


print(sum(get_unique_numbers()))
