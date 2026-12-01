from typing import Counter

with open("in.txt") as f:
    numLines = 2002
    a = []
    for _ in range(numLines):
        a.append(int(f.readline().strip()))
    print(Counter(a).most_common()[-1][0]*Counter(a).most_common()[-2][0]*Counter(a).most_common()[-3][0])
