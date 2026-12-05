buttons = open("2026/05/input.txt").read().replace("[", "").replace("]", "").split()

def push(display, button): #push a button (display is a string)
    if len(button) == 1: #[A]
        if display == "0": #special case for empty display
            return button
        
        return display + button
    elif button[0] == '*': #[*A]
        return str(int(display) * int(button[1]))
    elif button[0] == '/': #[/A]
        return str(int(display) // int(button[1]))
    elif "->" in button: #[A->B]
        return display.replace(button[0], button[3])
    elif button == "oct":
        return oct(int(display))[2:] #must remove '0o' from the beginning of the string
    elif button == "bksp":
        if not display[:-1]: #special case for newly empty display
            return "0"

        return display[:-1]

def search(display, pushes_left):
    if pushes_left <= 0:
        return set([display])

    found = set()
    found.add(display) #can also choose to press no buttons
    for button in buttons:
        found.update(search(push(display, button), pushes_left - 1))

    return found

found = search("0", 3)
total = sum([int(i) for i in found])
print(total)