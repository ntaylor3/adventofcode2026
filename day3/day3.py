# count number of squares in a map of trees, either allowing trees to be skewed or not
def count_squares(map, allowRotation):
    squares = 0
    for i in range(len(map)):
        for j in range(len(map[i])):
        # found a tree
            if map[i][j] == "#":
                # look for more trees to the right (and down if skewing is on)
                for l in range(i, len(map) if allowRotation else i+1):
                    for k in range(j+1, len(map[i])):
                            if map[l][k] == "#":
                                # work out x axis distance and y axis rotation
                                distance = k - j
                                offset = l - i
                                # check for trees at correct distances
                                if(i+distance < len(map) and j-offset >= 0 and l+distance < len(map) and k-offset >= 0 and map[i+distance][j-offset] == "#" and map[l+distance][k-offset] == "#"):
                                    squares += 1

    return squares


f = open("day3/day3.txt", "r")
map = []
for line in f:
    map.append(list(line.strip()))

print("Part 1: " + str(count_squares(map, False)))
print("Part 2: " + str(count_squares(map, True)))
                        