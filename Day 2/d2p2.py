d = {'r':{'r': 6, 'o': 1, 'y': 2, 'g':3, 'b': 4, 'v': 5},
     'o':{'r': 5, 'o': 6, 'y': 1, 'g':2, 'b': 3, 'v': 4}, 
     'y':{'r': 4, 'o': 5, 'y': 6, 'g':1, 'b': 2, 'v': 3}, 
     'g':{'r': 3, 'o': 4, 'y': 5, 'g':6, 'b': 1, 'v': 2}, 
     'b':{'r': 2, 'o': 3, 'y': 4, 'g':5, 'b': 6, 'v': 1}, 
     'v':{'r': 1, 'o': 2, 'y': 3, 'g':4, 'b': 5, 'v': 6}, 
    }

longest_route = "rvbgyo"

# A function that calculates the distance travelled by a series of waypoints
def calculate_distance(waypoints):
    this_waypoint = 'r'
    distance = 0
    for c in waypoints:
        distance += d[this_waypoint][c]
        this_waypoint = c
    return distance

# Rearrange the instructions
for line in open("C:\\Users\\john\\Dropbox\\Documents\\Advent Of Code 2026\\Day 2\\input.txt", "r").read().split("\n"):
    # Count how many of each letter there are in the instructions
    letter_count = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
    for c in line:
        letter_count[c] = 1 if c not in letter_count.keys() else letter_count[c] + 1

    # Rearrange the letters in the order of the longest route
    waypoints = ""
    for c in longest_route:
        waypoints += c * letter_count[c]

    # Print the distance travelled by the rearranged waypoints
    print(calculate_distance(waypoints))


