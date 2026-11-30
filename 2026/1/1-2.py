with open("in.txt") as f:
    numLines = 10
    # numLines = 4493
    for _ in range(numLines):
        line = f.readline().strip()