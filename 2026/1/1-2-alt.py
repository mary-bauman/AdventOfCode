from collections import Counter

with open("in.txt") as f:
    a = map(int, f)
    c = Counter(a)
    print(c.most_common()[-1][0]*c.most_common()[-2][0]*c.most_common()[-3][0])