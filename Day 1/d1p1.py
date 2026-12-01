# open and read the input file into a list of strings
input = open("C:\\Users\\john\\Dropbox\\Documents\\Advent Of Code 2026\\Day 1\\input.txt", "r").read().split("\n")

d = dict()
for line in input:
    if line in d.keys():
        d[line] += 1
    else:
        d[line] = 1

# Sort d by value
sorted_d = sorted(d.items(), key=lambda x: x[1], reverse=True)

# Multiply the keys of the top 3
print(int(sorted_d[0][0]) * int(sorted_d[1][0]) * int(sorted_d[2][0]))