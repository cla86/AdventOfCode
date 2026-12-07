#!/usr/bin/env python3

from collections import deque
import re, itertools

with open("input.txt") as f:
    data = f.read()

buttons = re.findall(r"\[(.*?)\]", data)

def instructions(button, value, part=1):
    s_val = str(value)

    if button == "bksp":
        r = int(s_val[:-1]) if len(s_val) > 1 else 0
    elif button == "oct":
        r = int(oct(value)[2:])
    elif "->" in button:
        a, b = button.split("->")
        r = int(s_val.replace(a, b))
    elif button.startswith("*"):
        r = value * int(button[1:])
    elif button.startswith("/"):
        r = value // int(button[1:])
    elif button.isdigit():
        r = int(s_val + button) if value != 0 else int(button)
    else:
        r = value
    
    if part == 1:
        return r
    if part == 2:
        return r if r <= 9999 else value

# part 1
s = {0}
for combo in itertools.product(buttons, repeat=3):
    value = 0
    for button in combo:
        value = instructions(button, value)
        s.add(value)
print("Part1", sum(s))

# part 2
visited = {0}
queue = deque([0])

while queue:
    value = queue.popleft()
    for button in buttons:
        nxt = instructions(button, value, part=2)
        if nxt not in visited:
            visited.add(nxt)
            queue.append(nxt)

print("Part2", sum(visited))
