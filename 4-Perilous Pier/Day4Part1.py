# https://adventofcode.com/2026/day/4

# Counts minimum instructions (AKA repeating characters) to create input strings
def solve(fileName):
    instructionsCount = 0
    barcodes = [list(i) for i in open(fileName,"r").read().strip().split("\n")]

    for bar in barcodes:
        for instrLen in range(1, len(bar)+1):   # Check all instruction lengths

            success = True
            for startingIndex in range(instrLen):
                currentChars = {'?'}
                for i in range(startingIndex, len(bar), instrLen):
                    currentChars.add(bar[i])
                if len(currentChars) > 2:
                    success = False
                    break

            if success:
                instructionsCount += instrLen
                break

    return instructionsCount

#print(solve("4-Perilous Pier/unitTest1.txt"))   # Answer: 16
print(solve("4-Perilous Pier/input.txt"))