#find centre of square graph
from collections import defaultdict, deque
import math

#create adjacency list implementation of graph
adjlist = defaultdict(set)
filename = "day6_input.txt"

with open(filename, 'r') as file:
    for line in file:
        node, nbors = line.split("-")
        node = node.strip()
        for neighbour in nbors.split(","):
            adjlist[int(node.strip())].add(int(neighbour.strip()))
            adjlist[int(neighbour.strip())].add(int(node.strip()))

#print(adjlist)
print(len(adjlist))
print(int(math.sqrt(len(adjlist))))

corners = defaultdict(set)

for node, nbors in adjlist.items():
    if len(nbors) == 2:
        corners[node].update(nbors)

print(corners)

def bfs(adjlist, start, end):
    queue = deque([(start, 0)])
    mark = {start}

    while queue:
        node, dist = queue.popleft()
        if node == end:
            return dist
        for n in adjlist[node]:
            if n not in mark:
                mark.add(n)
                queue.append((n, dist + 1))

    return -1 

def get_distances(adjlist, start):
    dist = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for n in adjlist[node]:
            if n not in dist:
                dist[n] = dist[node] + 1
                queue.append(n)

    return dist

ls_dist = []

#part 1: find the light in the centre
for node, nbors in corners.items():
    ls_dist.append(get_distances(adjlist, node))
    print(node)

for node in adjlist:
    if len({d[node] for d in ls_dist}) == 1:
        print("centre:", node)