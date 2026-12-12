class Range:
    def __init__(self, lower, upper):
        self.lower = lower #inclusive
        self.upper = upper #inclusive

    def size(self):
        return self.upper - self.lower + 1 #+1 because both higher and lower are inclusive

    def subtract(self, num):
        if self.lower != None:
            self.lower -= num

        if self.upper != None:
            self.upper -= num

    def subtract_from(self, num):
        if self.lower != None:
            self.lower = num - self.lower

        if self.upper != None:
            self.upper = num - self.upper

        self.lower, self.upper = self.upper, self.lower #swap bounds

lines = open("2026/11/input.txt").read().splitlines()

target = 2026
ranges = [Range(target, target)] #initially, the only number that works is the target itself
for line in lines[::-1]: #going in reverse
    line = line.replace("acc = ", "")
    symbols = line.split()

    next_ranges = [] #hold ranges for next iteration here to avoid concurrent modification

    for r in ranges:
        t = Range(r.lower, r.upper) #transformed range
        if symbols[0] == "acc": #acc + num
            t.subtract(int(symbols[2]))
        else: #num - acc
            t.subtract_from(int(symbols[0]))

        if len(symbols) == 7: #has a condition
            compared = int(symbols[6]) #operand of comparator
            comparator = symbols[5]

            if comparator == "<": #transformed range must match the condition, original range must NOT match it
                t.upper = min(compared - 1, t.upper)
                r.lower = max(compared, r.lower)
            elif comparator == ">":
                t.lower = max(compared + 1, t.lower)
                r.upper = min(compared, r.upper)

            for added in (r, t):
                if added.size() > 0: #only permit ranges that contain at least 1 number
                    next_ranges.append(added)
        else: #no condition
            next_ranges.append(t)

    next_ranges.sort(key=lambda r: r.lower) #order ranges by their lower bound in ascending order

    ranges = [] #ranges from next_ranges go in here once merged

    while next_ranges: #merge all ranges, repeatedly merging ranges with lowest bound first
        first = next_ranges.pop(0)
        ranges.append(first)

        while next_ranges:
            second = next_ranges[0]

            overlaps = first.lower <= second.lower <= first.upper + 1 #+1 to connect ranges that differ by 1

            if overlaps:
                next_ranges.remove(second)

                first.upper = max(first.upper, second.upper) #merge
            else:
                break #once no merge is made, move on to next range

total = 0
for r in ranges:
    total += r.size()

print(total)