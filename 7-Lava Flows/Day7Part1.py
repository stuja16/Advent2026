# https://adventofcode.com/2026/day/7

# Given list of lights and their orthogonal connections, find the center node of the graph
def solve(fileName):
    known = {}              # Known/given coord points
    needsReference = []     # Unknown points w/ 1 given reference point
    between = []            # Unknown points directly btw 2 given reference points

    # Parse input
    input = open(fileName,"r").read().strip().split("\n")
    for point in input:
        if "at" in point:
            currentPoint = point.replace(" is at ",",").split(",")
            known[currentPoint[0]] = (int(currentPoint[1]),int(currentPoint[2]))
        elif "from" in point:
            currentPoint = point.replace(" is ",",").replace(" from ",",").replace("+","").split(",")
            needsReference.append(currentPoint)
        elif "between" in point:
            currentPoint = point.replace(" is between "," and ").split(" and ")
            between.append(currentPoint)

    # Loop until 'SHOVEL' is locatable
    while True:     # If 'SHOVEL' is not findable, will loop infinitely
        for point, dx, dy, ref in needsReference:
            if ref in known:
                known[point] = (known[ref][0]+int(dx),known[ref][1]+int(dy))
                needsReference.remove([point, dx, dy, ref])

        for point, ref1, ref2 in between:
            if (ref1 in known) and (ref2 in known):
                x1,y1 = known[ref1]
                x2,y2 = known[ref2]
                px = int(abs(x2-x1)/2 + min(x1,x2))
                py = int(abs(y2-y1)/2 + min(y1,y2))
                known[point] = (px,py)
                between.remove([point, ref1, ref2])

        if 'SHOVEL' in known:
            return str(known['SHOVEL'][0]) + "," + str(known['SHOVEL'][1])

# print(solve("7-Lava Flows/unitTest.txt"))   # Answer: 10185,13797
print(solve("7-Lava Flows/input.txt"))