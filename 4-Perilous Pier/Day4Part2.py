# https://adventofcode.com/2026/day/4#part2

# Counts minimum instructions (AKA repeating characters) to create the input string
def solve(fileName):
    instructionsCount = 0
    barcode = open(fileName,"r").read().strip().replace("\n","")

    for instrLen in range(1, len(barcode)+1):   # Check all instruction lengths

        success = True
        for startingIndex in range(instrLen):
            currentChars = {'?'}
            for i in range(startingIndex, len(barcode), instrLen):
                currentChars.add(barcode[i])
            if len(currentChars) > 2:
                success = False
                break

        if success:
            instructionsCount += instrLen
            break

    return instructionsCount

#print(solve("4-Perilous Pier/unitTest2.txt"))   # Answer: 16
print(solve("4-Perilous Pier/input.txt"))