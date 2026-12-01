#!/usr/bin/env python3

from collections import Counter

with open('input_small.txt') as f:
    data = [int(line.strip()) for line in f.readlines()]

# part 1
most_common = Counter(data).most_common(3)
product = 1
for num, _ in most_common:
    product *= num
print(product)

# part 2
last_common = Counter(data).most_common()[-3:]
product = 1
for num, _ in last_common:
    product *= num
print(product)