# https://adventofcode.com/2026/day/3

# Check for squares w/ corner coords in 'row' and 'row2'
def checkForGridlikeSquares(row, row2, diff):
    count = 0

    # Double scans, but (j-i) check prevents double counting
    for i in row:
        if i not in row2:   continue

        for j in row:
            if (not i == j) and (j in row2) and (j-i == diff):
                count += 1

    return count

# Counts # of squares made by '#' characters
def solve(fileName):
    squareCount = 0

    input = [list(i) for i in open(fileName,"r").read().strip().split("\n")]
    gridWidth = len(input[0])
    treeCoords = []

    # Turn grid into coords of trees
    for trees in input:
        tempCoords = []
        for i in range(gridWidth):
            if trees[i] == '#':
                tempCoords.append(i)
        treeCoords.append(tempCoords)

    # Check coords for squares
    for i in range(len(treeCoords)-1):
        for j in range(i+1, len(treeCoords)):
            squareCount += checkForGridlikeSquares(treeCoords[i],treeCoords[j], j-i)

    return squareCount

#print(solve("3-Foggy Forest/unitTest1.txt"))   # Answer: 1
print(solve("3-Foggy Forest/input.txt"))