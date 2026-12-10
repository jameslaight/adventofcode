class Connection(): #a connection between nodes, can be None, True, or False
    def __init__(self):
        self.state = None

class Node():
    def __init__(self):
        self.connections = {}
        self.loop = None #id of this node's loop

    def is_connected(self, other):
        if not other:
            return False

        return self.connections[other].state == True

    def get_connected(self):
        connected = []

        for other in self.connections:
            if self.connections[other].state == True:
                connected.append(other)

        return connected

lines = open("2026/09/input.txt").read().splitlines()
width = len(lines[0])
height = len(lines)

grid = []
for y in range(height):
    grid.append([Node() for _ in range(width)])

def get(x, y):
    if x < 0 or x >= width or y < 0 or y >= height:
        return None
    
    return grid[y][x]

for x in range(width):
    for y in range(height):
        node = get(x, y)

        for dx, dy in ((1, 0), (0, 1)):
            other = get(x + dx, y + dy)

            if other:
                connection = Connection() #connection is shared
                node.connections[other] = connection
                other.connections[node] = connection

        char = lines[y][x]
        if char != '.':
            delta_chars_pairs = {(1, 0): "-FL", (-1, 0): "-J7", (0, 1): "|7F", (0, -1): "|LJ"}

            for delta, chars in delta_chars_pairs.items():
                dx, dy = delta
                other = get(x + dx, y + dy)

                if other:
                    node.connections[other].state = char in chars

#assign loop ids
id = 0 #next id to assign
for x in range(width):
    for y in range(height):
        node = get(x, y)

        if node.loop != None: #skip nodes that have already been assigned an id
            continue

        queue = [node]
        seen = set()
        while queue:
            node = queue.pop(0)
            node.loop = id

            for next in node.get_connected():
                if not next in seen:
                    seen.add(next)
                    queue.append(next)

        id += 1

changed = True
while changed: #repeat until grid is unchanged
    changed = False

    for y in range(height):
        for x in range(width):
            node = get(x, y)
            connections = node.connections

            for other, connection in connections.items():
                if node.loop == other.loop and connection.state == None:
                    connection.state = False #no loops allowed
                    changed = True

            on, off, unset = 0, 0, 0 #calculate number of connections that are true/false/none
            for connection in connections.values():
                if connection.state == True:
                    on += 1
                elif connection.state == False:
                    off += 1
                else:
                    unset += 1

            off += 4 - len(connections) #connections that do not exist (off the board) count as off

            if unset > 0: #if there are connections still to set
                if on == 2:
                    for connection in connections.values():
                        if connection.state == None:
                            connection.state = False
                    changed = True
                elif off == 2:
                    for other, connection in connections.items():
                        if connection.state == None:
                            connection.state = True

                            replaced_loop = other.loop
                            for x in range(width): #combine loops by setting all replaced_loops to node.loop
                                for y in range(height):
                                    n = get(x, y)

                                    if n.loop == replaced_loop:
                                        n.loop = node.loop
                    changed = True

unclosed = [] #finally, find the 2 adjacent nodes with exactly 1 true connection to close the loop
for x in range(width):
    for y in range(height):
        node = get(x, y)

        if len(node.get_connected()) == 1:
            unclosed.append(node)

if len(unclosed) == 2:
    unclosed[0].connections[unclosed[1]].state = True #connect the nodes and close the loop

print_times = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
total = 0
for y in range(height):
    for x in range(width):
        node = get(x, y)

        up = node.is_connected(get(x, y - 1))
        down = node.is_connected(get(x, y + 1))
        left = node.is_connected(get(x - 1, y))
        right = node.is_connected(get(x + 1, y))

        char = lines[y][x]

        if right:
            if left:
                char = '-'
            elif down:
                char = 'F'
            elif up:
                char = 'L'
        elif left:
            if down:
                char = '7'
            elif up:
                char = 'J'
        elif up and down:
            char = '|'

        if char in print_times:
            total += print_times[char] * (1 + (x * 1000 + y))

print(total)