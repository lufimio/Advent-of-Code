def parseline(line):
    goal = [c == "#" for c in line[line.index('[') + 1: line.index(']')]]
    buttons = []
    lastEnd = 0
    for i in range(line.count('(')):
        start, end = line.index('(', lastEnd), line.index(')', lastEnd)
        lastEnd = end + 1
        buttons.append([int(i) for i in line[start + 1:end].split(',')])
    joltages = [int(i) for i in line[line.index('{') + 1: line.index('}')].split(',')]
    return goal, buttons, joltages


with open('10/input') as f:
    machines = [parseline(line) for line in f.readlines()]

total = 0
for goal, buttons, _ in machines:
    leastButtons = float('inf')
    for bitmask in range(2**len(buttons)):
        selection = [button for i, button in enumerate(buttons) if bitmask & (1 << i)]
        current = [False for _ in goal]
        for button in selection:
            current = [(not val) if i in button else (val) for i, val in enumerate(current)]
        if current == goal and len(selection) < leastButtons:
            leastButtons = len(selection)
    total += leastButtons

print(total)
