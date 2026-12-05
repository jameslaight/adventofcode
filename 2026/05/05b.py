buttons = open("2026/05/input.txt").read().replace("[", "").replace("]", "").split()

def push(display, button): #push a button (display is a string)
    if len(button) == 1: #[A]
        if display == "0": #special case for empty display
            out = button
        else:
            out = display + button
    elif button[0] == '*': #[*A]
        out = str(int(display) * int(button[1]))
    elif button[0] == '/': #[/A]
        out = str(int(display) // int(button[1]))
    elif "->" in button: #[A->B]
        out = display.replace(button[0], button[3])
    elif button == "oct":
        out = oct(int(display))[2:] #must remove '0o' from the beginning of the string
    elif button == "bksp":
        if not display[:-1]: #special case for newly empty display
            out = "0"
        else:
            out = display[:-1]

    if len(out) > 4: #too large!
        return display
    else:
        return out

found = set(["0"])
queue = ["0"]

while queue:
    display = queue.pop(0)

    for button in buttons:
        next = push(display, button)

        if not next in found:
            found.add(next)
            queue.append(next)

total = sum([int(i) for i in found])
print(total)