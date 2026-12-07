# build initial dictionary of connections
rules = list()
f = open("day7/day7.txt", "r")
for line in f:
    rules.append(line.strip())

points = dict()

# PART 1: Resolve all points
while not "SHOVEL" in points :
    for rule in rules:
        code = rule.split(" ")[0]
        # if we haven't finalised this point yet...
        if not code in points:
            # for simple coordinates, just add them to the dictionary
            if rule.find(" is at ") > -1:
                coords = rule[rule.rfind(" "):].split(",")
                points[code] = (int(coords[0]), int(coords[1]))
            # for relative coordinates, check if that point is in the dictionary yet and calculate
            elif rule.find(" from ") > -1 :
                reference = rule[rule.rfind(" ")+1:]
                if reference in points:
                    coords = rule[rule.rfind(" is ")+4:]
                    coords = coords[:coords.find(" ")+1]
                    coords = coords.split(",")
                    points[code] = (points[reference][0] + int(coords[0]), points[reference][1] + int(coords[1]))
            # for between coordinates, check if both points are in the dictionary and calculate
            elif rule.find(" between ") > -1:
                fragments = rule.split(" ")
                if fragments[3] in points and fragments[5] in points:
                    points[code] = ((points[fragments[3]][0] + points[fragments[5]][0]) // 2, (points[fragments[3]][1] + points[fragments[5]][1]) // 2)

print(f"Part 1: {points['SHOVEL'][0]},{points['SHOVEL'][1]}")