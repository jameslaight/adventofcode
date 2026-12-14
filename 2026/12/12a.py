from queue import PriorityQueue

mundane_grids = {}
recursive_grids = {}

lines = open("2026/12/input.txt").read().splitlines()
for i in range(2):
    lines.append("") #add 2 newlines below final grid to make it consistent with other grids
while lines:
    name = lines.pop(0)[6]
    lines.pop(0) #consume a line

    grid = []
    while line := lines.pop(0):
        grid.append(line)
    recursive_grids[name] = grid

    grid = []
    while line := lines.pop(0):
        grid.append(line)
    mundane_grids[name] = grid

    lines.pop(0) #consume a line

dynamic_programming = {}
def distance(grid_name, entry_dir, exit_dir, level):
    dynamic_entry = (grid_name, entry_dir, exit_dir, level)
    if dynamic_entry in dynamic_programming:
        return dynamic_programming[dynamic_entry]

    grid = mundane_grids[grid_name] if level == 0 else recursive_grids[grid_name]
    width, height = len(grid[0]), len(grid)
    
    def get(x, y):
        if 0 <= x < width and 0 <= y < height:
            return grid[y][x]
        else:
            return "#"

    match entry_dir:
        case (1, 0):
            start_pos = (0, height // 2)
        case (0, 1):
            start_pos = (width // 2, 0)
        case (-1, 0):
            start_pos = (width - 1, height // 2)
        case (0, -1):
            start_pos = (width // 2, height - 1)

    match exit_dir: #ends 1 tile off grid
        case (-1, 0):
            end_pos = (-1, height // 2)
        case (0, -1):
            end_pos = (width // 2, -1)
        case (1, 0):
            end_pos = (width, height // 2)
        case (0, 1):
            end_pos = (width // 2, height)

    initial_state = (0, start_pos, entry_dir) #state format: (length, pos, dir)
    queue = PriorityQueue()
    queue.put(initial_state)
    seen = set() #seen format: (length, pos)
    while queue.qsize() > 0:
        length, pos, dir = queue.get()
        x, y = pos
        dx, dy = dir
        c = get(x, y)

        if pos == end_pos:
            dynamic_programming[dynamic_entry] = length
            return length

        if (pos, dir) in seen:
            continue
        seen.add((pos, dir))

        for next_dir in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            ndx, ndy = next_dir

            if dx == -ndx and dy == -ndy: #no moving backwards
                continue

            nx, ny = x + ndx, y + ndy

            if (nx, ny) != end_pos and get(nx, ny) == "#": #blocked
                continue

            if level == 0: #working on a mundane map
                next_length = length + 1
            else:
                calculated_distance = distance(c, dir, next_dir, level - 1)

                if calculated_distance == None: #no path
                    continue

                next_length = length + calculated_distance 

            queue.put((next_length, (nx, ny), next_dir))

    dynamic_programming[dynamic_entry] = None
    return None

steps = distance('T', (1, 0), (1, 0), 8 + 1) #+1 recursion level because T must first be deployed in recursive mode
steps -= 1 #we start inside the warehouse instead of 1 step outside of it, -1 step
print(steps)