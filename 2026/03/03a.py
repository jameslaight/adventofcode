lines = open("2026/03/input.txt").read().splitlines()
grid = []

for line in lines:
    grid.append([c == '#' for c in line])

rows, columns = len(grid), len(grid[0])

total = 0
for row in range(rows): #iterate over all positions
    for column in range(columns):
        if not grid[row][column]: #skip non-trees
            continue
        
        for reach in range(1, min(rows - row, columns - column)): #iterate over possible square sizes
            if grid[row + reach][column] and grid[row][column + reach] and grid[row + reach][column + reach]:
                total += 1

print(total)