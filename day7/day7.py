from z3 import *

# boo to this kind of puzzle! suspected it was a z3 job from the start but couldn't make it work
# needed help from reddit to identify precision issue: https://www.reddit.com/r/adventofcode/comments/1yexojr/2026_day_07_part_2_every_year_this_happens_sooner/19tr8r38mblcw/

rules = list()
f = open("day7/day7.txt", "r")
for line in f:
    rules.append(line.strip())

# create X and Y variables for each code, including ones not on left hand side
s = Solver()
points = dict()
for rule in rules:
    codes = rule.split(" ")
    for code in codes:
        if not code in points and code.isupper():
            points[code] = (Real(f"{code}_x"), Real(f"{code}_y"))

# build solver constraints
for rule in rules:
    code = rule.split(" ")[0]
    # for simple coordinates, just add them to the dictionary
    if rule.find(" is at ") > -1:
        coords = rule[rule.rfind(" "):].split(",")
        s.add(points[code][0] == int(coords[0]))
        s.add(points[code][1] == int(coords[1])) 
    # for relative coordinates
    elif rule.find(" from ") > -1 :
        reference = rule[rule.rfind(" ")+1:]
        coords = rule[rule.rfind(" is ")+4:]
        coords = coords[:coords.find(" ")+1]
        coords = coords.split(",")
        s.add(points[code][0] == points[reference][0] + int(coords[0]))
        s.add(points[code][1] == points[reference][1] + int(coords[1]))
    # for between coordinates
    elif rule.find(" between ") > -1:
        fragments = rule.split(" ")
        s.add(points[code][0] * 2 == points[fragments[3]][0] + points[fragments[5]][0])
        s.add(points[code][1] * 2 == points[fragments[3]][1] + points[fragments[5]][1])

s.check()
print("Part 1: {},{}".format(s.model()[points["SHOVEL"][0]], s.model()[points["SHOVEL"][1]]))
print("Part 2: {},{}".format(s.model()[points["X"][0]], s.model()[points["X"][1]]))