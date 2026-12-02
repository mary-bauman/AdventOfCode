from typing import Counter

with open("in.txt") as f:
    numLines = 2002
    a = []
    for _ in range(numLines):
        line = f.readline().strip()
        a.append(int(line))
        
    ans = Counter(a).most_common(3)
    print(ans[0][0]*ans[1][0]*ans[2][0])