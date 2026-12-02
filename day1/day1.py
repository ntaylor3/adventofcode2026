f = open("day1/day1.txt", "r")

dict = dict()

# Count the number of occurrences of each number in the file
for line in f.readlines():
    if dict.get(line.strip()) is not None:
        dict[line.strip()]+= 1
    else:
        dict[line.strip()]=1

keys = [0, 0, 0]
values = [0, 0, 0]

# Find the three numbers with the highest occurrences
for key in dict.keys():
    if dict[key] > values[0]:
        values[2] = values[1]
        keys[2] = keys[1]
        values[1] = values[0]
        keys[1] = keys[0]
        values[0] = dict[key]
        keys[0] = key
    elif dict[key] > values[1]:
        values[2] = values[1]
        keys[2] = keys[1]
        values[1] = dict[key]
        keys[1] = key
    elif dict[key] > values[2]:
        values[2] = dict[key]
        keys[2] = key

print("Part 1: " + str(int(keys[0]) * int(keys[1]) * int(keys[2])))

keys = [0, 0, 0]
values = [9999, 9999, 9999]

# Find the three numbers with the lowest occurrences
for key in dict.keys():
    if dict[key] < values[0]:
        values[2] = values[1]
        keys[2] = keys[1]
        values[1] = values[0]
        keys[1] = keys[0]
        values[0] = dict[key]
        keys[0] = key
    elif dict[key] < values[1]:
        values[2] = values[1]
        keys[2] = keys[1]
        values[1] = dict[key]
        keys[1] = key
    elif dict[key] < values[2]:
        values[2] = dict[key]
        keys[2] = key

print("Part 2: " + str(int(keys[0]) * int(keys[1]) * int(keys[2])))