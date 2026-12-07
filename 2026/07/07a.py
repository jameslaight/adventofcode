import re #first import

lines = open("2026/07/input.txt").read().splitlines()

relevant = {} #all instructions relevant to each instruction
for line in lines:
    locations = re.findall("[A-Z]+", line)

    for location in locations:
        relevant.setdefault(location, []).append(line)

positions = {} #dynamic programming
def find(location, previous): #previous is set of all requested locations thus far, preventing infinite recursion
    if location in previous: #not allowed if already visited
        return None
    given_previous = set(previous)
    given_previous.add(location) #argument to give to this call's find()s

    if location in positions:
        return positions[location]
    pos = None

    for line in relevant[location]:
        if "at" in line: #X is at x,y
            pos = tuple([int(i) for i in line.split()[-1].split(",")])

            break
        elif "from" in line: #X is +x,+y from Y
            locs_in_line = re.findall("[A-Z]+", line)
            reversed = locs_in_line[1] == location
            locs_in_line.remove(location)
            other_loc = locs_in_line[0]

            other_pos = find(other_loc, given_previous)
            if other_pos == None: #position not found
                continue
            other_x, other_y = other_pos

            dx, dy = [int(i) for i in line.split()[2].split(",")]
            if reversed: #if reversed, invert delta
                dx, dy = -dx, -dy

            pos = (other_x + dx, other_y + dy)

            break
        elif "between" in line: #X is between Y and Z
            locs_in_line = re.findall("[A-Z]+", line)
            in_middle = locs_in_line[0] == location #whether location is the middle location
            locs_in_line.remove(location) #locs_in_line now contains the 2 other locations

            pos1 = find(locs_in_line[0], given_previous) #if in_middle is false, this will be the middle location
            pos2 = find(locs_in_line[1], given_previous)

            if pos1 == None or pos2 == None: #one or both positions not found
                continue

            x1, y1 = pos1
            x2, y2 = pos2

            if in_middle: #location is in the middle
                pos = ((x1 + x2) // 2, (y1 + y2) // 2)
            else: #location is on the end
                pos = ((x1 + (x1 - x2)), y1 + (y1 - y2))

            break

    positions[location] = pos
    return pos

x, y = find("SHOVEL", set())
print(str(x) + "," + str(y))