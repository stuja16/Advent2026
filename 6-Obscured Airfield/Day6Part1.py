# https://adventofcode.com/2026/day/6

from math import sqrt

# Given list of lights and their orthogonal connections, find the center node of the graph
def solve(fileName):
    input = open(fileName,"r").read().strip().split("\n")
    connections = {}    # Dictionary with light nodes as keys, value=set of all directly connected lights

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
    for i in range(2, centerCoord+1):
        # Horizontal
        for node in connections[grid[(i-1,0)]] - set(grid.values()):
            if len(connections[node]) == 3:
                grid[(i,0)] = node
                break

        # Vertical
        for node in connections[grid[(0,i-1)]] - set(grid.values()):
            if len(connections[node]) == 3:
                grid[(0,i)] = node
                break

    # Same process as outer frame, but working inwards line by line
    for i in range(1, centerCoord+1): # Current row/column
        [grid[(i,i)]] = connections[grid[(i-1,i)]].intersection(connections[grid[(i,i-1)]]) - set(grid.values())
        for j in range(i+1, centerCoord+1):
            # Horizontal
            [grid[(j,i)]] = connections[grid[(j-1,i)]].intersection(connections[grid[(j,i-1)]]) - set(grid.values())

            # Vertical
            [grid[(i,j)]] = connections[grid[(i-1,j)]].intersection(connections[grid[(i,j-1)]]) - set(grid.values())

    return grid[centerCoord,centerCoord]

#print(solve("6-Obscured Airfield/unitTest.txt"))   # Answer: 6
print(solve("6-Obscured Airfield/input.txt"))