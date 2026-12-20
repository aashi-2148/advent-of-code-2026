#find centre of graph
from collections import defaultdict

#create adjacency list implementation of graph
adjlist = defaultdict(set)
filename = "input.txt"

with open(filename, 'r') as file:
    for line in file:
        node, nbors = line.split("-")
        node = node.strip()
        for neighbour in nbors.split(","):
            adjlist[int(node.strip())].add(int(neighbour.strip()))
            adjlist[int(neighbour.strip())].add(int(node.strip()))
            