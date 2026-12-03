lines = open("2026/03/input.txt").read().splitlines()
grid = []

for line in lines:
    grid.append([c == '#' for c in line])

rows, columns = len(grid), len(grid[0])

def is_tree(row, column):
    if row < 0 or row >= rows or column < 0 or column >= columns:
        return False

    return grid[row][column]

total = 0
for row in range(rows): #iterate over all positions
    for column in range(columns):
        if not grid[row][column]: #skip non-trees
            continue

        for row_reach in range(0, rows - row): #iterate over all possible down-left movements
            for column_reach in range(1, columns - column): #anything column_reach == 0 could detect is detected by row_reach == 0 as well
                if is_tree(row + row_reach, column + column_reach) and is_tree(row + row_reach + column_reach, column + column_reach - row_reach) and is_tree(row + column_reach, column - row_reach):
                    total += 1

print(total)