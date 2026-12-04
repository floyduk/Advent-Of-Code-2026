def does_it_match(segment, line):
    index = len(segment)
    while index < len(line):
        for i in range(len(segment)):
            if index+i >= len(line):
                break
            if segment[i] == "?":
                if line[index+i] == "?":
                    # Segment char can stay as a "?"
                    continue
                else:
                    # Segment char must become the line char
                    segment[i] = line[index+i]
            else:
                if line[index+i] == "?":
                    # Segment char can stay as is
                    continue
                else:
                    if segment[i] != line[index+i]:
                        return(False)
        index += len(segment)
    return(True)

answer = 0
line=""
for linebit in open("C:\\Users\\john\\Dropbox\\Documents\\Advent Of Code 2026\\Day 4\\input.txt", "r").read().split("\n"):
    line = line + linebit

for l in range(1,len(line)+1):
    segment = line[:l]
    if does_it_match(list(segment), line):
        answer += l
        break

print(answer)