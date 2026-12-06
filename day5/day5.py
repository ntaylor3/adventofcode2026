import sys

# this feels a bit dirty! 
sys.setrecursionlimit(10**6)


# define command set and results set
f = open("day5/day5.txt", "r")
commands = f.readline().strip().split()
for i in range(len(commands)):
    commands[i] = commands[i][1:-1]
results = {0}

# recursively try every command on the given input. if limit is a positive number,
# it will only try that number of commands in total
def try_buttons(input : int, command = "", limit = -1):
    output = 0
    if(command != None and command != ""): # special case for first call
        # run the command        
        if command == "bksp":
            output = input // 10
        elif command == "oct":
            output = int(oct(input)[2:])
        elif command.startswith("*"):
            output = input * int(command[1:])
        elif command.startswith("/"):
            output = input // int(command[1:])
        elif command.find("->") == 1:
            input = str(input)
            output = int(input.replace(command[:1], command[3:]))
        else:
            output = (input * 10) + int(command)

        # ignore 5 digit results
        if output > 9999:
            output = input

        # finish if we've seen the number before, otherwise add it
        if output in results:
            return
        else:
            results.add(output)

    # finish if we've reached the limit
    if limit == 0:
        return
            
    # try every command
    for nextCommand in commands:
        try_buttons(output, nextCommand, limit - 1)
    
# part 1, limited to 3 commands
try_buttons(0, "", 3)
total = 0
for result in results:
    total += result
print("Part 1: " + str(total))

# part 2, unlimited commands
results = {0}
try_buttons(0, "", -1)
total = 0
for result in results:
    total += result
print("Part 2: " + str(total))