acc = 2026

f = open("day11/day11.txt", "r")
instructions = f.readlines()
for line in instructions:
    parts = line.split(" ")

    # run instruction when condition is met 
    if len(parts) < 6 or (parts[7] == "<" and acc < int(parts[8])) or (parts[7] == ">" and acc > int(parts[8])):
        if(parts[2] == "acc"):
            acc += int(parts[4])
        else:
            acc = int(parts[2]) - acc

print("Part 1: " + str(acc))

instructions.reverse()
numbers = {2026}
for line in instructions:
    parts = line.split(" ")
    newNumbers = set()

    for number in numbers:    
        # if the instruction has a condition and the condition was not met, keep the original number
        if len(parts) > 6 and ((parts[7] == "<" and number >= int(parts[8])) or (parts[7] == ">" and number <= int(parts[8]))):
            newNumbers.add(number)

        # reverse the instruction
        if(parts[2] == "acc"):
            number = number - int(parts[4])
        else:
            number = int(parts[2]) - number

        # add only if the new number would have met the condition!
        if len(parts) < 6 or ((parts[7] == "<" and number < int(parts[8])) or (parts[7] == ">" and number > int(parts[8]))):
            newNumbers.add(number)

    numbers = newNumbers

print("Part 2: " + str(len(numbers)))