lines = open("2026/11/input.txt").read().splitlines()

acc = 1455

for line in lines:
    line = line.replace("acc = ", "")
    symbols = line.split()

    if symbols[0] == "acc": #acc + num
        result = acc + int(symbols[2])
    else: #num - acc
        result = int(symbols[0]) - acc

    if len(symbols) == 7: #has a condition
        compared = int(symbols[6])

        if symbols[5] == "<":
            accept = acc < compared
        elif symbols[5] == ">":
            accept = acc > compared
    else: #no condition
        accept = True

    if accept:
        acc = result #accept result into accumulator

print(acc)