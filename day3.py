"""
#...#
.....
.....
.....
#...#
"""
#count trees

def is_tree(char):
    return char == "#"

lines = []
with open("day3_input.txt", "r") as f:
    for l in f:
        line = list(l.strip())
        lines.append(line)
        #print(line)

print(len(lines), len(lines[0]))

count = 0
squares = []
trees = []
for i in range(len(lines)):
    for j in range(len(lines[i])):
        if is_tree(lines[i][j]):
            trees.append((i, j))

for tree in trees:
    r = tree[0]
    c = tree[1]
    for k in range(1, min(len(lines) - r, len(lines[0]) - c)):
        if not (r, c, k) in squares: #has to be square not rectangle
            if is_tree(lines[r + k][c]) and is_tree(lines[r][c + k]) and is_tree(lines[r + k][c + k]):
                #print((r, c), (r, c + k), (r + k, c), (r + k, c + k))
                squares.append((r, c, k))
                count += 1

print(count)