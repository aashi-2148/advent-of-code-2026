#find the password
import re 

def extend_seed(seed, size):
    ex = seed
    i = 0
    counter = 1
    while len(ex) < size:
        rev = ex[i:i + counter]
        rev = rev[::-1]
        ex = ex + rev
        i += 1
        counter += 1
    return ex

def solve(filename):
    with open(filename, 'r') as f:
        contents = f.read().split("\n")
    print(contents)
    _, seed = contents[0].split(": ")
    start = int(re.findall(r'\d+', contents[1])[0])
    length = int(re.findall(r'\d+', contents[2])[0])
    ex = extend_seed(seed, length + start)
    return ex[start - 1: start + length - 1]

print(solve("day8_input.txt"))