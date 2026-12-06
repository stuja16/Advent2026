# https://adventofcode.com/2026/day/3#part2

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
    gridHeight, gridWidth = len(input), len(input[0])
    treeCoords = []

    # Turn grid into coords of trees
    for trees in input:
        tempCoords = []
        for i in range(gridWidth):
            if trees[i] == '#':
                tempCoords.append(i)
        treeCoords.append(tempCoords)

    # Check coords for squares
    for y1 in range(gridHeight-1):
        for x1 in treeCoords[y1]:   # key tree is 'top left' no matter rotation

            for xOffset in range(1, gridWidth-x1):
                for yOffset in range(0, gridHeight-y1):
                    if y1+yOffset+xOffset >= gridHeight: continue
                    if (x1+xOffset in treeCoords[y1+yOffset]) and (x1-yOffset in treeCoords[y1+xOffset]) and (x1+xOffset-yOffset in treeCoords[y1+yOffset+xOffset]):
                        squareCount += 1

    return squareCount

#print(solve("3-Foggy Forest/unitTest2.txt"))   # Answer: 196
print(solve("3-Foggy Forest/input.txt"))