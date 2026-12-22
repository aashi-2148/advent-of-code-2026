#find shovel coordinates
import re

filename = "day7_input.txt"
locations = {}
with open(filename, 'r') as f:
    for line in f:
        key, pos = line.strip().split(" is ")
        locations[key] = pos

def parse(pos):
    numbers = [float(n) for n in re.findall(r'-?\d+(?:\.\d+)?', pos)]
    return numbers

def get_loc(locations, coords, k):
    print("key is: ", k)
    x = coords.get(k)
    if coords.get(k) == None:
        x = find_prev(locations, coords, k)
    return x

def find_prev(locations, coords, key):
    pos = locations.get(key)
    if pos == None:
        print("uh-oh! i don't know how to do part 2 yet")
        return
    if pos.startswith("at"):
        #print("at")
        c = parse(pos)
        #print("c is:", c)
        coords[key] = (int(c[0]), int(c[1]))
    elif pos.startswith("between"):
        #print("between")
        c = pos.removeprefix("between ").split(" and ")
        #print("c  is: ", c)
        a = get_loc(locations, coords, c[0])
        b = get_loc(locations, coords, c[1])
        coords[key] = ((b[0] + a[0])/2, (b[1] + a[1])/2)
    elif "from" in pos:
        #print("from")
        coord, a = pos.split(" from ")
        #print("coord is:", coord)
        #print("a is:", a)
        c = parse(coord)
        #print("c is:", c)
        d = get_loc(locations, coords, a)
        e = (c[0] + d[0], c[1] + d[1])
        coords[key] = e
    return coords[key]

coords = {}
print(find_prev(locations, coords, "SHOVEL"))
#print(find_prev(locations, coords, "X"))
#print(locations)