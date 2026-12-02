# https://adventofcode.com/2026/day/1

from collections import Counter

def solve(fileName):
    input = [int(i) for i in open(fileName,"r").read().strip().split("\n")]
    freqList = Counter(input)

    one,two,three = 0,0,0
    first,second,third=0,0,0
    for id in freqList:
        count = freqList[id]
        if count > one:
            three = two
            third = second
            two = one
            second = first
            one = count
            first = id
        elif count > two:
            three = two
            third = second
            two = count
            second = id
        elif count > three:
            three = count
            third = id

    return first * second * third


#print(solve("1-Dusty Shed/unitTest.txt"))   # Answer: 186276
print(solve("1-Dusty Shed/input.txt"))