def solve_barcade(barcode):
        match = False
        length = 0
        while match == False and length < len(barcode):
            #get increadingly long substrings
            length += 1
            fragment = barcode[:length]
            #check against subsequent substrings of same length
            match = True
            for i in range(length, len(barcode)):
                #first time we encounter a ?, set that value
                if fragment[i % length] == "?":
                    fragment = fragment[:i % length] + barcode[i] + fragment[i % length + 1:]
                #compare characters, ignoring ?, and give up if they don't match
                if barcode[i] != "?" and barcode[i] != fragment[i % length]:
                    match = False
                    break

        return length

    
f = open("day4/day4.txt", "r")
total = 0
bigline = ""

for line in f:
    total += solve_barcade(line.strip())
    bigline += line.strip()
total2 = solve_barcade(bigline)

print("Part 1: ", total)
print("Part 2: ", total2)