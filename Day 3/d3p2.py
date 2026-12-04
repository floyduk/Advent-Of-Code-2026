from itertools import combinations

map = []
for line in open("C:\\Users\\john\\Dropbox\\Documents\\Advent Of Code 2026\\Day 3\\input.txt", "r").read().split("\n"):
    map.append(line)

# Find coordinates of all the trees
trees = []
for y in range(len(map)):
    for x in range(len(map[y])):
        if map[y][x] == '#':
            trees.append((x, y))
print(trees)

squares = set()
for (t1i, tree1), (t2i, tree2) in combinations(enumerate(trees), 2):
    # Calculate the coordinates of the other two corners of the square
    xdiff = tree2[0] - tree1[0]
    ydiff = tree2[1] - tree1[1]
    tree3 = (tree1[0] + ydiff, tree1[1] - xdiff)
    tree4 = (tree2[0] + ydiff, tree2[1] - xdiff)

    # Check if the other two corners are also trees
    # Sort the list of trees so that corner lists are always in the same order
    # no matter which corner we started from. Avoids duplicates in the set of squares.
    if tree3 in trees and tree4 in trees:
        square = (t1i, t2i, trees.index(tree3), trees.index(tree4))
        square = tuple(sorted(square))
        squares.add(square)

print(len(squares))