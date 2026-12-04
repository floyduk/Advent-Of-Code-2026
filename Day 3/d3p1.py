map = []
for line in open("C:\\Users\\john\\Dropbox\\Documents\\Advent Of Code 2026\\Day 3\\input.txt", "r").read().split("\n"):
    map.append(line)

count_square = 0
for y in range(len(map)):
    for x in range(len(map[y])):
        if map[y][x] == '#':
            start = (x, y)
            for x2 in range(x+1, len(map[y])):
                if map[y][x2] == '#':
                    side_length = x2 - x
                    if y+side_length < len(map) and map[y+side_length][x] == '#' and map[y+side_length][x2] == '#':
                        count_square += 1

print(count_square)