from collections import Counter

with open("in.txt") as f:
    s = f.readline().strip()
    keys = [c for c in s]
    ans = 0
    roygbv = ["r", "o", "y", "g", "b", "v"]
    curRoy = 0

    print(keys)


    for key in keys:
        while roygbv[curRoy] != key:
            curRoy += 1
            curRoy %= 6
            ans += 1
        ans += 1
        curRoy += 1
        curRoy %= 6
   


    print(ans-1)