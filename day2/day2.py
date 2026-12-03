# numerical values for each color
values = {
    "r" : 0,
    "o" : 1,
    "y" : 2,
    "g" : 3,
    "b" : 4,
    "v" : 5
}
# order to put colours in for part 2, sorting for maximum distance
orderedColors = ['r', 'v', 'b', 'g', 'y', 'o']

# calculate distance travelled for a programme
def run_program(input):
    current = 0
    total = 0
    # work out difference between current and next colour
    for char in input:
        next = values[char]
        diff = next - current
        # correct when we overflow into a new roygbv
        if diff < 1:
            diff += 6
        total += diff
        current = next
    return total

# build new string with colours in order of maximum distance
def sort_program(input):
    output = ""
    for color in orderedColors:
        for i in range(input.count(color)):
            output += color
    return output

f = open("day2/day2.txt", "r")
input = f.readline()

total = run_program(input)    
print("Part 1: " + str(total))

total = run_program(sort_program(input))
print("Part 2: " + str(total))


