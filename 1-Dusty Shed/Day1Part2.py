# https://adventofcode.com/2026/day/1#part2

from collections import Counter
import sys

def solve(fileName):
    input = [int(i) for i in open(fileName,"r").read().strip().split("\n")]
    freqList = Counter(input)

    one,two,three = sys.maxsize,sys.maxsize,sys.maxsize
    first,second,third=0,0,0
    for id in freqList:
        count = freqList[id]
        if count < one:
            three = two
            third = second
            two = one
            second = first
            one = count
            first = id
        elif count < two:
            three = two
            third = second
            two = count
            second = id
        elif count < three:
            three = count
            third = id

    return first * second * third


#print(solve("1-Dusty Shed/unitTest.txt"))   # Answer: 193050
print(solve("1-Dusty Shed/input.txt"))