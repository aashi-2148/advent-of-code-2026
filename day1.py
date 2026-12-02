#get three most frequently occurring integers

#open file, use dictionary to keep track of counts
counts = {}
ls = []
filename = "day1_input.txt"
with open(filename, "r") as f:
    for line in f:
        counts[line.strip()] = counts.get(line.strip(), 0) + 1
        ls.append(line.strip())
#just to make sure all the data is present
print("first 10:", ls[:10])
print("last 10:", ls[len(ls)-10:len(ls)])

#sort counts
sorted_counts = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))

most = []
least = []
for i in range(0, 3):
    x = (max(sorted_counts, key=sorted_counts.get))
    y = min(sorted_counts, key=sorted_counts.get)
    most.append(x)
    least.append(y)
    del sorted_counts[x]
    del sorted_counts[y]

print("most: ", most)
print("least: ", least)