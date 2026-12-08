# https://adventofcode.com/2026/day/6#part2

from math import sqrt

def rotateAroundReferencePoint(x1,y1,x0,y0):
    # Clockwise: x->y; -y->x
    return (x0-(y1-y0),y0+(x1-x0))

def flipVertically(x1,y1,x0,y0):
    # Flip vertically
    return (x1,y0-(y1-y0))

# Given graph from P1 and expected coordinates for lights '1', '2', and '3', find coordinates of '2026'
def solve(fileName):
    input = open(fileName,"r").read().strip().split("\n")
    connections = {}    # Dictionary with light nodes as keys, value=set of all directly connected lights

    # Given reference nodes
    oneTarget = (47,30)
    twoTarget = (29,59)
    threeTarget = (56,35)

    # Build graph
    for i in input:
        connectionList = i.split("-")
        primaryLight = connectionList[0]
        secondaryLights = connectionList[1].split(",")
        try:
            connections[primaryLight].update(secondaryLights)
        except:
            connections[primaryLight] = set(secondaryLights)

        for light in secondaryLights:
            try:
                connections[light].add(primaryLight)
            except:
                connections[light] = set()
                connections[light].add(primaryLight)

    # Locate center node
    sideLength = int(sqrt(len(connections)))
    centerCoord = sideLength // 2

    grid = {}
    found = set()
    for light in connections:   # Find corner to be origin
        if len(connections[light]) == 2:
            grid[(0,0)] = light
            grid[(1,0)],grid[(0,1)] = list(connections[light])
            found.add(light)
            found.update(connections[light])
            break

    # Create outer frame
    # Working outward, begin w/ all connections from previous node, exclude already in grid, & check # of connections
    # Note: only need one quadrant (Q2) to locate the center node
    for i in range(2, sideLength):
        # Horizontal
        for node in connections[grid[(i-1,0)]] - set(grid.values()):
            if len(connections[node]) <= 3:
                grid[(i,0)] = node
                break

        # Vertical
        for node in connections[grid[(0,i-1)]] - set(grid.values()):
            if len(connections[node]) <= 3:
                grid[(0,i)] = node
                break

    # Same process as outer frame, but working inwards line by line
    for i in range(1, sideLength): # Current row/column
        [grid[(i,i)]] = connections[grid[(i-1,i)]].intersection(connections[grid[(i,i-1)]]) - set(grid.values())
        for j in range(i+1, sideLength):
            # Horizontal
            [grid[(j,i)]] = connections[grid[(j-1,i)]].intersection(connections[grid[(j,i-1)]]) - set(grid.values())

            # Vertical
            [grid[(i,j)]] = connections[grid[(i-1,j)]].intersection(connections[grid[(i,j-1)]]) - set(grid.values())

    # Find reference nodes; shift grid to align node '1'
    for key, val in grid.items():
        if val == '1':
            oneLoc = key
        elif val == '2':
            twoLoc = key
        elif val == '3':
            threeLoc = key
        elif val == '2026':
            targetLoc = key

    linearShift = (oneTarget[0]-oneLoc[0], oneTarget[1]-oneLoc[1])
    oneLoc = (oneLoc[0]+linearShift[0],oneLoc[1]+linearShift[1])
    twoLoc = (twoLoc[0]+linearShift[0],twoLoc[1]+linearShift[1])
    threeLoc = (threeLoc[0]+linearShift[0],threeLoc[1]+linearShift[1])
    targetLoc = (targetLoc[0]+linearShift[0],targetLoc[1]+linearShift[1])

    # Find transformation to orient grid
    for flip in range(2):
        if flip ==1:
            # Flip grid
            twoLoc = flipVertically(*twoLoc,*oneLoc)
            threeLoc = flipVertically(*threeLoc,*oneLoc)
            targetLoc = flipVertically(*targetLoc,*oneLoc)

        for _ in range(4):  # Rotate
            if twoLoc == twoTarget and threeLoc ==threeTarget:
                return str(targetLoc[0]) + "," + str(targetLoc[1])

            twoLoc = rotateAroundReferencePoint(*twoLoc,*oneLoc)
            threeLoc = rotateAroundReferencePoint(*threeLoc,*oneLoc)
            targetLoc = rotateAroundReferencePoint(*targetLoc,*oneLoc)

    return "Function failed: orientation not found"

# UnitTest doesn't work for this part, but you can modify variables manually to change from one to the other
# print(solve("6-Obscured Airfield/unitTest.txt"))   # Answer: 12,22
print(solve("6-Obscured Airfield/input.txt"))