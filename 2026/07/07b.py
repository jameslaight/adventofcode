import re, z3 #second import

lines = open("2026/07/input.txt").read().splitlines()

system = z3.Solver()

symbols = {} #all symbols used in z3, values are of (x, y) format

for line in lines:
    locs = re.findall("[A-Z]+", line)

    syms = [] #symbols to use this loop
    for loc in locs:
        if not loc in symbols:
            symbols[loc] = z3.Reals(loc + "x " + loc + "y")

        syms.append(symbols[loc])

    x, y = 0, 1 #used to make list accesses more clear

    if len(syms) == 1: #X is at x,y
        ax, ay = [int(i) for i in line.split()[3].split(",")]

        system.add(syms[0][x] == ax)
        system.add(syms[0][y] == ay)
    elif len(syms) == 2: #X is +x,+y from Y
        dx, dy = [int(i) for i in line.split()[2].split(",")]

        system.add(syms[1][x] + dx == syms[0][x])
        system.add(syms[1][y] + dy == syms[0][y])
    elif len(syms) == 3: #X is between Y and Z
        system.add(syms[1][x] + syms[2][x] == 2 * syms[0][x])
        system.add(syms[1][y] + syms[2][y] == 2 * syms[0][y])

system.check()
target_x, target_y = [system.model().eval(symbols["X"][c]) for c in (x, y)]
print(str(target_x) + "," + str(target_y))