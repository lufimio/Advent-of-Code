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


with open('10/input2') as f:
    machines = [parseline(line) for line in f.readlines()]




total = 0
for _, buttons, goal in machines:
    possible, count = greedySearch(buttons, goal, [0 for _ in goal])
    total += count

print(total)
