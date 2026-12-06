# https://adventofcode.com/2026/day/5

# Decide which type of button was pressed and enact its function on num
def decodeButton(button, num):
    if button == "bksp":                # [bksp]
        return int("0" + str(num)[:-1])
    elif button == "oct":               # [oct]
        return int(oct(num)[2:])
    elif len(button) == 4:              # [A->B]
        return int(str(num).replace(button[0],button[-1]))
    elif len(button) == 1:              # [A]
        return int(str(num) + button)
    elif button[0] == "*":              # [*A]
        return num * int(button[-1])
    else:                               # [/A]
        return num // int(button[-1])

# Sums all unique results of pressing any 3 keys on the "fancy microwave"
def solve(fileName):
    availableButtons = open(fileName,"r").read().strip().replace("[","").replace("]","").split(" ")
    possibleTimes = {0}

    for button1 in availableButtons:
        for button2 in availableButtons:
            for button3 in availableButtons:
                possibleTimes.add(decodeButton(button3, decodeButton(button2, decodeButton(button1, 0))))

    sumOfResults = 0
    for result in possibleTimes:
        sumOfResults += result

    return sumOfResults

#print(solve("5-Rhythmic Factory/unitTest.txt"))   # Answer: 4268
print(solve("5-Rhythmic Factory/input.txt"))