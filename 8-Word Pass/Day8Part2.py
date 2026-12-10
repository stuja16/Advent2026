# https://adventofcode.com/2026/day/8#part2

from math import isqrt # Get integer i which is greatest integer <= the true sqrt

def matchIndexToSeedIndex(i, sl):
    # Math helpfully provided by u/edo360: https://www.reddit.com/r/adventofcode/comments/1yfzghu/2026_day_8_word_pass/
    # n = (1 + isqrt(8(i - SL) + 1)) // 2
    # k = i - SL - n(n-1)/2
    # j = 2n - 2 - k

    while True:
        n = (1 + isqrt(8*(i - sl) + 1)) // 2
        k = i - sl - n*(n-1)/2
        j = int(2*n - 2 - k)

        if j < sl:
            return j
        else:
            i = j

# Generate password using the seed
def solve(fileName):
    # Parse input
    _,seed,_,start,_,length = open(fileName,"r").read().strip().replace(": ","\n").split("\n")
    start = int(start) + 100000000000000    # Part 2 constraint
    end = start + int(length)
    sl = len(seed)
    password = ""

    for i in range(start, end):
        j = matchIndexToSeedIndex(i-1,sl)   # Subtract 1 to correct for 0-based index
        password += seed[j]

    return password

print(solve("8-Word Pass/unitTest.txt"))   # Answer: edebcaac
print(solve("8-Word Pass/input.txt"))