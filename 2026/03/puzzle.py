#!/usr/bin/env python3

import itertools

with open('input.txt') as f:
    forest = [list(line.strip()) for line in f]

def find_trees(forest):
    positions = itertools.product(range(len(forest)), range(len(forest[0])))
    return [(r, c) for r, c in positions if forest[r][c] == '#']

# part 1
def find_squares(trees):
    tree_set = set(trees)
    squares = []

    for top, row_trees in itertools.groupby(sorted(trees), key=lambda tree: tree[0]):
        columns = [col for _, col in row_trees]

        for left, right in itertools.combinations(columns, 2):
            bottom = top + right - left
            corners = ((top, left), (top, right), (bottom, left), (bottom, right))

            if set(corners) <= tree_set:
                squares.append(corners)

    return squares

print(len(find_squares(find_trees(forest))))