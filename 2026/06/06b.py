lines = open("2026/06/input.txt").read().splitlines()

adjacent = {} #map of adjacent nodes
for line in lines:
    split = line.split("-")
    alpha = int(split[0])
    connected = [int(i) for i in split[1].split(",")]

    for beta in connected:
        adjacent.setdefault(alpha, []).append(beta)
        adjacent.setdefault(beta, []).append(alpha)

size = int(len(adjacent.keys()) ** 0.5) #length of square == sqrt of number of nodes

corners = []
for node in adjacent.keys(): #find 4 corners
    if len(adjacent[node]) == 2:
        corners.append(node)

flag = False #break program flag
for corner in corners: #guess which corner should be placed at (0, 0)
    if flag:
        break

    inners = adjacent[corner]

    for guesses in [[(0, 1), (1, 0)], [(1, 0), (0, 1)]]: #guess positions of chosen corner's connections, trying to place them at (1, 0)/(0, 1)
        positions = {}
        positions[corner] = (0, 0)

        queue = [] #node ids to place
        queue.extend(adjacent[corner])
        seen = set(queue)

        while queue:
            node = queue.pop(0)
            adjacent_and_placed = [] #nodes that are adjacent AND have been assigned a position
            for connected in adjacent[node]:
                if connected in positions:
                    adjacent_and_placed.append(connected)

            if guesses: #first 2 nodes to be placed (the corner's adjacent nodes) are assigned a position from guesses
                x, y = guesses.pop(0)
            elif len(adjacent_and_placed) == 2: #not on bottom or left edge, 2 reference nodes
                x0, y0 = positions[adjacent_and_placed[0]]
                x1, y1 = positions[adjacent_and_placed[1]]

                x = max(x0, x1) #find max of x
                y = max(y0, y1) #find max of y
            elif len(adjacent_and_placed) == 1: #on bottom or left edge, one reference node
                x, y = positions[adjacent_and_placed[0]] #copy position

                if x == 0: #this node is on the x boundary
                    y += 1 #increment y
                else: #this node is on the y boundary
                    x += 1 #increment x

            positions[node] = (x, y)

            for next in adjacent[node]: #find next node ids to place
                if not next in seen:
                    seen.add(next)
                    queue.append(next)

        one_x, one_y = positions[1]
        two_x, two_y = positions[2]
        three_x, three_y = positions[3]

        if one_x - two_x == 47 - 29 and one_x - three_x == 47 - 56 and one_y - two_y == 30 - 59 and one_y - three_y == 30 - 35:
            year_x, year_y = positions[2026]
            year_x += 47 - one_x #corner of real grid may not be at (0, 0) - calculate x offset and apply to answer
            year_y += 30 - one_y #also calculate and apply y offset

            print(str(year_x) + "," + str(year_y))

            flag = True
            break