waypoints = open("2026/02/input.txt").read()

waypoint_locs = {}
colours = "roygbv"
for i in range(len(colours)):
    waypoint_locs[colours[i]] = i

waypoint_counts = {c: 0 for c in colours}
for waypoint in waypoints:
    waypoint_counts[waypoint] += 1

distance = 0
current_loc = waypoint_locs['r']
for i in range(0, -len(colours), -1):
    colour = colours[i]
    next_loc = waypoint_locs[colours[i]]

    if waypoint_counts[colour] > 0:
        distance += next_loc - current_loc #first jump to colour
        if next_loc <= current_loc: #deal with wraparound
            distance += len(waypoint_locs)

        distance += len(colours) * (waypoint_counts[colour] - 1) #robot will then exhaust the rest of the colour

        current_loc = next_loc

print(distance)