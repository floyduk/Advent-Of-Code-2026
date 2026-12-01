d = dict()
for line in open("C:\\Users\\john\\Dropbox\\Documents\\Advent Of Code 2026\\Day 1\\input.txt", "r").read().split("\n"):
    d[line] = 1 if line not in d.keys() else d[line] + 1 

sorted_d = sorted(d.items(), key=lambda x: x[1], reverse=True)

print(int(sorted_d[-1][0]) * int(sorted_d[-2][0]) * int(sorted_d[-3][0]))