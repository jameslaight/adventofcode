from queue import PriorityQueue

def solve(grids):
    def get(grid, x, y): #didn't know you could define functions inside of functions
        width = len(grid[0])
        height = len(grid)

        if x < 0 or x >= width or y < 0 or y >= height:
            return '#'

        return grid[y][x]

    def find(grid, char):
        width = len(grid[0])
        height = len(grid)
        
        for x in range(width):
            for y in range(height):
                if get(grid, x, y) == char:
                    return (x, y)

        return None

    starts = tuple(find(grid, '@') for grid in grids)
    ends = tuple(find(grid, 'S') for grid in grids)

    heatmaps = [] #map of distances of each cell from the shelter on each grid
    for i in range(len(grids)):
        grid = grids[i]
        heatmap = {}

        initial_state = (ends[i], 0) #state format: ((x, y), heat)
        queue = [initial_state]
        seen = set()
        seen.add(ends[i])

        while queue:
            pos, heat = queue.pop(0)
            x, y = pos
            heatmap[pos] = heat

            for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                nx, ny = x + dx, y + dy
                
                if get(grid, nx, ny) != "#" and not (nx, ny) in seen:
                    seen.add((nx, ny))
                    queue.append(((nx, ny), heat + 1))

        heatmaps.append(heatmap)
    
    initial_state = (0, starts, 0) #state format: (score, ((x1, y1), (x2, y2)...), length)
    queue = PriorityQueue()
    queue.put(initial_state)
    seen = set()
    while queue:
        state = queue.get()
        _, positions, length = state

        if positions in seen:
            continue
        seen.add(positions)

        if positions == ends: #found, state will be best path
            break

        for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            new_positions = []

            highest_heat = 0 #found using the precomputed heatmaps
            for i in range(len(grids)):
                grid = grids[i]
                pos = positions[i]
                x, y = pos
                nx, ny = x + dx, y + dy

                if get(grid, nx, ny) == "#": #do not move
                    nx, ny = x, y

                new_pos = (nx, ny)
                new_positions.append(new_pos)

                highest_heat = max(heatmaps[i][new_pos], highest_heat)

            new_positions = tuple(new_positions) #type safety never heard of it
            score = length + 1 + highest_heat
            queue.put((score, new_positions, length + 1))

    _, _, length = state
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

    total *= solve(grids)

print(total)