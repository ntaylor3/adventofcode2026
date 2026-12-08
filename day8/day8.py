# needed a lot of hints for this and its crazy slow ... not happy!

# scroll back in time to see where the target character came from
# target is 1 indexed like the puzzle
def find_character(seed, target, calculated_length, depth):
    seed_length = len(seed)
    while target > seed_length:

        current_start = calculated_length - depth + 1
        # if the target would have been added in this iteration, find the source of that character
        if target >= current_start:
            distance_from_end = calculated_length - target
            source_position = depth + distance_from_end
            target = source_position

        # reduce sizes for next iteration
        calculated_length -= depth
        depth -= 1

    return seed[target-1]


def calculate_password(seed, start, length):
    
    # calculate how many iteration are going to be needed for this password to be generated
    # there is almost certainly a very simple formula for this...
    current_length = len(seed)
    iterations = 0
    while current_length < length + start:
        iterations += 1
        current_length += iterations

    # find each character of the password's original location
    password = ""
    for i in range(length):
        password += find_character(seed, start + i, current_length, iterations)
    return password

f = open("day8/day8.txt", "r")
seed = f.readline().split(": ")[1].strip()
password_start = int(f.readline().split(": ")[1])
password_length = int(f.readline().split(": ")[1])

print("Part 1: " + calculate_password(seed, password_start, password_length))
print("Part 2: " + calculate_password(seed, password_start + 100000000000000, password_length))