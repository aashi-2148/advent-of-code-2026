#roygbvroygbvroygbvroygbv

characters = ['r', 'o', 'y', 'g', 'b', 'v']

#
def compute(char, current):
    if characters[current] == char:
        return 6
    len = characters.index(char) - current
    if len < 0:
        len = len + 6
    return len

#open file, 
count = 0
current = 0
filename = "day2_input.txt"
with open(filename, "r") as f:
    for line in f:
        for char in line:
            if char not in characters:
                break
            count += compute(char, current)
            current = characters.index(char)
            #print(f"char: {char}, current: {current}, count: {count}")
print(count)