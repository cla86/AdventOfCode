#!/usr/bin/env python3

from collections import Counter
from math import prod

with open('input_small.txt') as f:
    counts = Counter(int(line) for line in f)

# part 1
most_common = counts.most_common(3)
product = prod(num for num, _ in most_common)
print(product)

# part 2
last_common = counts.most_common()[-3:]
product = prod(num for num, _ in last_common)
print(product)