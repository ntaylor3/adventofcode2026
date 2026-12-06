# recursively try every command on the given input. if limit is a positive number,
# it will only try that number of commands in total
def push_button(input : int, command : str):
    # run the command        
    output = 0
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

    return output

# define command set
f = open("day5/day5.txt", "r")
commands = f.readline().strip().split()
for i in range(len(commands)):
    commands[i] = commands[i][1:-1]

# run three iterations of the command set
outputs = {0}
for i in range(3):
    inputs = set(outputs)
    outputs = {0}
    for input in inputs:
        for command in commands:
            output = push_button(input, command)
            outputs.add(output)
total = 0
for output in outputs:
    total += output
print("Part 1: " + str(total))

# run indefinitely until no new outputs are generated
# could probably be optimised to not run the same input twice, but it runs fast enough anyway!
outputs = {0}
while True:
    len_before = len(outputs)
    inputs = set(outputs)
    outputs = {0}
    for input in inputs:
        for command in commands:
            output = push_button(input, command)
            outputs.add(output)

    if len(outputs) == len_before: #finish when no new outputs are generated
        break

total = 0
for output in outputs:
    total += output
print("Part 2: " + str(total))