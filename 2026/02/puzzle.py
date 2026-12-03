#!/usr/bin/env python3

with open('input.txt') as f:
    program = list(f.read())

order = ['r', 'o', 'y', 'g', 'b', 'v']
start = 'r'

# part 1
steps = 0
for color in program:
    if start == color:
        steps += 6
    else:
        current = order.index(start)
        next = order.index(color)
        distance = (next - current) % len(order)
        steps += distance
    start = color
print(steps)

# part 2
#program = list('rybryb')
from collections import Counter

remaining = Counter(program)
start = "r"
sequence = []
steps = 0

def distance(first, second):
    return (order.index(second) - order.index(first)) % len(order) or len(order)

while remaining:
    color = max(remaining, key=lambda item: distance(start, item))
    steps += distance(start, color)
    start = color
    remaining[color] -= 1
    if not remaining[color]:
        del remaining[color]

print(steps)