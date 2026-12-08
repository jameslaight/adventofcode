args = [line.split(": ")[1] for line in open("2026/08/input.txt").read().splitlines()]

seed = args[0]
start = int(args[1]) - 1
length = int(args[2])
end = start + length #exclusive!

password = seed
pos = 0
step = 1

while len(password) < end: #extend password
    password += password[pos:pos + step][::-1]
    pos += 1
    step += 1

print(password[start:end])