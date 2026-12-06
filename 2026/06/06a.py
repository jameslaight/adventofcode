lines = open("2026/06/input.txt").read().splitlines()

adjacent = {} #map of adjacent nodes
for line in lines:
    split = line.split("-")
    alpha = int(split[0])
    connected = [int(i) for i in split[1].split(",")]

    for beta in connected:
        adjacent.setdefault(alpha, []).append(beta)
        adjacent.setdefault(beta, []).append(alpha)

queue = []
for node in adjacent.keys(): #find 4 corners
    if len(adjacent[node]) == 2:
        queue.append(node)

seen = set(queue)
while queue:
    node = queue.pop(0)

    for next in adjacent[node]:
        if not next in seen:
            seen.add(next)
            queue.append(next)

print(node) #answer will be the final node to be searched