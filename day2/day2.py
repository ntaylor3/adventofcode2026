f = open("day2/day2.txt", "r")
input = f.readline

# numerical values for each color
values = {
    "r" : 0,
    "o" : 1,
    "y" : 2,
    "g" : 3,
    "b" : 4,
    "v" : 5
}

current = 0
total = 0

# work out difference between current and next colour
for char in input():
    next = values[char]
    diff = next - current
    # correct when we overflow into a new roygbv
    if diff < 1:
        diff += 6
    # add to total and move on
    total += diff
    current = next
    
print("Part 1: " + str(total))
