import math

# function to rotate a 2D grid 90 degrees clockwise
def rotate_grid(grid):
    # build a new blank grid the same size
    newgrid = grid.copy()
    for i in range(len(grid)):
        newgrid[i] = grid[i].copy()
    size = len(grid)

    # feed in the values
    for i in range(size):
        for j in range(size):
            newgrid[j][size - 1 - i] = grid[i][j]
            
    return newgrid

# build initial dictionary of connections
lights = dict()
f = open("day6/day6.txt", "r")
for line in f:
    # create this node if it doesn't exist yet
    parts = line.strip().split("-")
    id = parts[0]
    if id not in lights:
        lights[id] = set()

    # add connections, building reverse connections as well
    connections = parts[1].split(",")
    for connection in connections:
        lights[id].add(connection)
        # add the reverse connection
        if connection not in lights:
            lights[connection] = set()
        lights[connection].add(id)

# find the side length of the square
side = int(math.sqrt(len(lights)))

# find sets of corner and edge lights
corners = []
edges = []
for light in lights:
    if len(lights[light]) == 2:
        corners.append(light)
    elif len(lights[light]) == 3:
        edges.append(light)

# pick and arbitrary corner and one of its edges to start the top row
corner = corners[0]
topRow = [corner]
for edge in edges:
    if edge in lights[corner]:
        topRow.append(edge)
        break

# complete the top row by finding the next edge light connected to the previous one
for i in range(side - 2):
    currentLight = topRow[i+1]
    #print("Current light: " + str(currentLight))
    for connection in lights[currentLight]:
        if connection not in topRow and (connection in edges or connection in corners):
            topRow.append(connection)
            #print("Next edge found: " + str(connection))
            break

# build subsequent rows by looking for the final connected light we haven't already seen
rows = [topRow]
previousRow = []
for i in range(side - 1):
    currentRow = rows[i]
    nextRow = []
    for light in currentRow:
        for connection in lights[light]:
            if connection not in currentRow and connection not in previousRow :
                nextRow.append(connection)
                break
    rows.append(nextRow)
    previousRow = currentRow

print("Part 1: " + str(rows[int(side/2)][int(side/2)]))

# try all four possible orientations of the grid
for x in range(4):

    coord1 = ()
    coord2 = ()
    coord4 = ()

    # find coordinates for 1, 2 and 2026 in the current orientation of the grid
    for i in range(side):
        for j in range(side):
            if(rows[i][j] == "1"):
                coord1 = (j, i)
            elif(rows[i][j] == "2"):
                coord2 = (j, i)
            elif(rows[i][j] == "2026"):
                coord4 = (j, i)

    # calculate the offset between our position of 1 and the target coordinate (47,30)
    xOffset = abs(coord1[0] - 47)
    yOffset = abs(coord1[1] - 30)

    # if that offset also matches for coordinate 2, we've found the correct orientation
    if(coord2[0] + xOffset == 29 and coord2[1] + yOffset == 59):
        print("Part 2: " + str(coord4[0] + xOffset) + "," + str(coord4[1] + yOffset))
        break
    # otherwise, rotate the grid again
    else:
        rows = rotate_grid(rows)

    




