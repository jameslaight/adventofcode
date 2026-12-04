barcode = open("2026/04/input.txt").read().replace("\n", "")

for length in range(1, len(barcode)): #try ever increasing lengths of barcode (don't need to find the code, just the length)
    for i in range(length): #ensure it's possible to assign an instruction to each position
        colours = set([c for c in barcode[i::length]]) #set of colours that will be printed by this instruction
        if '?' in colours:
            colours.remove('?') #do not count wildcards

        if len(colours) > 1: #it is impossible to assign an instruction here if it has to print more than 1 colour
            break
    else: #if breaks naturally (all instructions found)
        print(length) #length is the answer
        break