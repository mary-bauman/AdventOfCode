from collections import Counter

with open('in.txt') as f:
    c = Counter(map(int, f))

vals = c.most_common(3)
print(vals[0][0]*vals[1][0]*vals[2][0])