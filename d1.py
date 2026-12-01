input_list = open("d1input.txt").read().splitlines()

import collections

# part 1
def mostCommon(input):
    count = collections.Counter(input)

    common = count.most_common(3)

    commonList = [int(common[i][0]) for i in range(len(common))]

    prod = 1

    for i in commonList:
        prod *= i

    return prod

print("Part 1 ans:")
print(mostCommon(input_list))

# part 2
def leastCommon(input):
    count = collections.Counter(input)

    for i in count:
        count[i] = 1000 - count[i]

    common = count.most_common(3)

    commonList = [int(common[i][0]) for i in range(len(common))]

    prod = 1
    for i in commonList:
        prod *= i
    return prod

print("Part 2 ans:")
print(leastCommon(input_list))

