f = open("day8/day8.txt", "r")
seed = f.readline().split(": ")[1].strip()
start = int(f.readline().split(": ")[1])
length = int(f.readline().split(": ")[1])

n = 1
while len(seed) < length + start - n:

    substring = seed[0:n]
    seed += substring[::-1]
    seed = seed[1:] # slice front off the string we no longer need
    n += 1

print("Part 1: " + seed[start-n:start-n+length])