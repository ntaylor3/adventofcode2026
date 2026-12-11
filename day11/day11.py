acc = 2026

f = open("day11/day11.txt", "r")
for line in f:
    parts = line.split(" ")

    # skip insturctions where condition not met
    if len(parts) > 6 and parts[7] == "<" and acc >= int(parts[8]):
        continue
    if len(parts) > 6 and parts[7] == ">" and acc <= int(parts[8]):
        continue

    # perform the instruction
    if(parts[2] == "acc"):
        acc += int(parts[4])
    else:
        acc = int(parts[2]) - acc

print("Part 1: " + str(acc))