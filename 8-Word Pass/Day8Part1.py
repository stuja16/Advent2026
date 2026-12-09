# https://adventofcode.com/2026/day/8

# Generate password using the seed
def solve(fileName):
    # Parse input
    _,seed,_,start,_,length = open(fileName,"r").read().strip().replace(": ","\n").split("\n")

    # Build password string
    iteration = 0
    while len(seed) <= int(start)+int(length):
        iteration += 1
        seed += seed[iteration-1:2*iteration-1][::-1]

    return seed[int(start)-1:int(start)+int(length)-1]

# print(solve("8-Word Pass/unitTest.txt"))   # Answer: dceacbed
print(solve("8-Word Pass/input.txt"))