def matches(code, target): #whether code will produce target
    for i in range(len(target)):
        if target[i] != '?' and code[i % len(code)] != target[i]:
            return False

    return True

def cost(code, target): #find cost of printing recursively
    if code and matches(code, target):
        return len(code)

    if target[len(code)] != '?': #if not wildcard, need to use the exact colour
        return cost(code + target[len(code)], target)
    else:
        l = [cost(code + c, target) for c in "roygbv"]
        return min(l) #continue with all letters and take minimum

lines = open("2026/04/input.txt").read().splitlines()

total = 0
for line in lines:
    total += cost("", line)

print(total)