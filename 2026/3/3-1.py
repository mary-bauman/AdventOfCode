from collections import Counter

with open("in.txt") as f:
    a = f.readlines()
    squares = 0

    for i, line in enumerate(a):
        for j, c in enumerate(line.strip()):
            if c == "#":
                #left, up
                leftUpMaxOffset = min(i, j)+1
                for offSet in range(1,leftUpMaxOffset):
                    if a[i - offSet][j] == "#":
                        if a[i - offSet][j - offSet] == "#":
                            if a[i][j - offSet] == "#":
                                squares += 1
        
    print(squares)