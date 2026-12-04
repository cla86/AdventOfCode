#!/usr/bin/env python3

import itertools

with open('input.txt') as f:
    barcodes = [line.strip() for line in f]

COLORS = ['r', 'o', 'y', 'g', 'b', 'v']


def recurring_pattern(colors):
    n = len(colors)
    for i in range(1, n):
        repeats = -(-n // i)  # ceil(n / i)
        if (colors[:i] * repeats)[:n] == colors:
            return colors[:i]
    return colors

def generate_patterns(colors):
    patterns = []
    combinations = itertools.product(COLORS, repeat=colors.count('?'))
    for combination in combinations:
        temp_colors = colors[:]
        for i, c in enumerate(temp_colors):
            if c == '?':
                temp_colors[i] = combination[0]
                combination = combination[1:]
        patterns.append(recurring_pattern(temp_colors))
    return patterns

instructions = 0
for barcode in barcodes:
    colors = list(barcode)
    if '?' in colors:
        possible_patterns = generate_patterns(colors)
        instructions += len(min(possible_patterns, key=len))
    else:
        recurring = recurring_pattern(colors)
        instructions += len(recurring)

print(instructions)