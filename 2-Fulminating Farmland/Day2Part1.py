# https://adventofcode.com/2026/day/2

# Map char colors to numeric values
def map(color):
    if color == "r": return 6
    elif color == "o": return 1
    elif color == "y": return 2
    elif color == "g": return 3
    elif color == "b": return 4
    return 5

def solve(fileName):
    input = [map(i) for i in open(fileName,"r").read().strip()]

    # Calculate 1st character dist
    dist = input[0]

    for i in range(len(input) - 1):
        if input[i] >= input[i+1]:
            dist += input[i+1] - input[i] + 6
        else:
            dist += input[i+1] - input[i]

    return dist

#print(solve("2-Fulminating Farmland/unitTest1.txt"))   # Answer: 16
print(solve("2-Fulminating Farmland/input.txt"))