import time

for i in range(1, 23 + 1):
    print("Getting supplies from star " + str(i))
    time.sleep(i / 23 / 2)

print("Delivering supplies...")
for i in range(3, 1 - 1, -1):
    print(str(i) + "!")
    time.sleep(1)

print("""VICTORY!
This felt like a brutal year that turned up the difficulty on Day 6 and never relented.
This was a lot of fun anyway and I learned a lot, especially improving on skills related to spotting algorithms.
That makes a 4 streak and I look forward to making it 5 next year!

Favourite puzzle: Day 10 (Interesting problem that forced an A* implementation with a very strange heuristic)
Worst puzzle: Day 7 (I don't find using Z3 very fun, but Part 1 was enjoyable)
Longest puzzle: Day 9 (I wrote an ultimately unneeded depth-first pathfinding algorithm that was unneeded)
Hardest puzzle: Day 10 (Solving the sample input wasn't too bad, but the optimisation was very tricky indeed)""")

#never give up