from math import floor

args = [line.split(": ")[1] for line in open("2026/08/input.txt").read().splitlines()]

seed = args[0]
start = int(args[1]) - 1 + 100000000000000 #oh no
length = int(args[2])
end = start + length #exclusive!

def triangle(n): #finds nth triangular number
    return floor((n / 2) * (n + 1))

def inv_triangle(n): #finds largest x such that triangle(x) <= n
    return floor(((8 * n + 1) ** 0.5 - 1) / 2)

targets = [] #indexes to target, character at target index == character at original index
for i in range(start, end): #find target index for each desired index of password
    while i >= len(seed): #iteratively apply formula to i until it is moved into seed's range
        s = i - len(seed) #offset i by seed's length to temporarily treat first non-seed character as index 0
        n = inv_triangle(s)
        i = 2 * n - (s - triangle(n)) #first character (including seed) is now properly index 0 again
    targets.append(i)

for target in targets:
    print(seed[target], end="")