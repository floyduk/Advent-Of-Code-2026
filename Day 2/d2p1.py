# The distances between each colour
d = {'r':{'r': 6, 'o': 1, 'y': 2, 'g':3, 'b': 4, 'v': 5},
     'o':{'r': 5, 'o': 6, 'y': 1, 'g':2, 'b': 3, 'v': 4}, 
     'y':{'r': 4, 'o': 5, 'y': 6, 'g':1, 'b': 2, 'v': 3}, 
     'g':{'r': 3, 'o': 4, 'y': 5, 'g':6, 'b': 1, 'v': 2}, 
     'b':{'r': 2, 'o': 3, 'y': 4, 'g':5, 'b': 6, 'v': 1}, 
     'v':{'r': 1, 'o': 2, 'y': 3, 'g':4, 'b': 5, 'v': 6}, 
    }

# Yes the real input only has one line but the sample.txt has several so we read all the lines
for line in open("C:\\Users\\john\\Dropbox\\Documents\\Advent Of Code 2026\\Day 2\\input.txt", "r").read().split("\n"):
    # Add the distance travelled between each step
    this_waypoint = 'r' # Start on red
    distance = 0
    for c in line:
        distance += d[this_waypoint][c]
        this_waypoint = c

    # Print the total distance travelled
    print(distance)