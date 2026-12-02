waypoints = open("2026/02/input.txt").read()

waypoint_locs = {}
colours = "roygbv"
for i in range(len(colours)):
    waypoint_locs[colours[i]] = i

current_loc = waypoint_locs['r']
distance = 0
for waypoint in waypoints:
    next_loc = waypoint_locs[waypoint]

    distance += next_loc - current_loc
    if next_loc <= current_loc: #deal with wraparound
        distance += len(colours)

    current_loc = next_loc

print(distance)