f = open("day8/day8.txt", "r")
seed = f.readline().split(": ")[1].strip()
start = int(f.readline().split(": ")[1])
length = int(f.readline().split(": ")[1])

n = 1
while len(seed) < length + start:
    seed += seed[n-1:n+n-1][::-1]
    n += 1

print("Part 1: " + seed[start-1:start+length-1])