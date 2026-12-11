def solve(grid):
    width = len(grid[0])
    height = len(grid)

    def get(x, y): #didn't know you could define functions inside of functions
        if x < 0 or x >= width or y < 0 or y >= height:
            return '#'

        return grid[y][x]

    out = False
    for x in range(width):
        for y in range(height):
            if get(x, y) == '@':
                start_x, start_y = x, y
                out = True
                break

        if out:
            break

    initial_state = ((start_x, start_y), 0) #state format: ((x, y), length)
    queue = [initial_state]
    seen = set()
    seen.add((start_x, start_y))
    while queue:
        state = queue.pop(0)
        pos, length = state
        x, y = pos

        if get(x, y) == "S": #found, state will be best path
            break

        for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            nx, ny = x + dx, y + dy

            if get(nx, ny) != "#" and not (nx, ny) in seen:
                seen.add((nx, ny))
                queue.append(((nx, ny), length + 1))

    _, length = state
    return length

lines = open("2026/10/input.txt").read().splitlines()

total = 1
while lines:
    joined = []

    while lines and (line := lines.pop(0)): #split grids vertically
        joined.append(line)

    joined = joined[1:-1] #while not required, this shaves off the top and bottom lines of '#'

    solid = [] #indexes of solid columns of #

    rows = len(joined)
    columns = len(joined[0])

    for column in range(columns):
        for row in range(rows):
            if joined[row][column] != '#':
                break
        else:
            solid.append(column)

    solid = solid[1:] #drop first column

    grids = [[] for _ in range(len(solid))]
    for row in range(rows):
        buffer = ""
        ticker = 0

        for column in range(1, columns): #skip first column as it is entirely '#'
            if column in solid:
                grids[ticker].append(buffer)
                buffer = ""
                ticker += 1
            else:
                buffer += joined[row][column]
                
    joined_total = 0
    for grid in grids:
        joined_total += solve(grid)
    total *= joined_total

print(total)