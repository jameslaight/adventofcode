ids = [int(line) for line in open("2026/01/input.txt").readlines()]

counts = {}

for id in ids:
    if id in counts:
        counts[id] += 1
    else:
        counts[id] = 1

sorted_ids = sorted(counts.keys(), key=lambda k: counts[k], reverse=True)
print(sorted_ids[0] * sorted_ids[1] * sorted_ids[2])