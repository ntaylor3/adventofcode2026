f = open("day3/day3.txt", "r")

map = []
for line in f:
    map.append(list(line.strip()))

squares = 0;
for i in range(len(map)):
    for j in range(len(map[i])):
       # found a tree
       if map[i][j] == "#":
           # look for more trees to the right
           for k in range(j+1, len(map[i])):
                if map[i][k] == "#":
                     # look for a pair of matching trees at the correct distance down the map
                     distance = k - j
                     if(i+distance < len(map) and map[i+distance][j] == "#" and map[i+distance][k] == "#"):
                         squares += 1

print("Part 1: " + str(squares))

squares = 0
for i in range(len(map)):
    for j in range(len(map[i])):
       # found a tree
       if map[i][j] == "#":
           # look for more trees to the right and down
           for l in range(i, len(map)):
               for k in range(j+1, len(map[i])):
                     if map[l][k] == "#":
                        # work out x axis distance and y axis rotation
                        distance = k - j
                        offset = l - i
                        # check for trees at correct distances
                        if(i+distance < len(map) and j-offset >= 0 and l+distance < len(map) and k-offset >= 0 and map[i+distance][j-offset] == "#" and map[l+distance][k-offset] == "#"):
                            squares += 1

print("Part 2: " + str(squares))
                        