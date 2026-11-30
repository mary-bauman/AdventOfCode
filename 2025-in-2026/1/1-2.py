with open("in.txt") as f:
    cur = 50
    numLines = 10
    # numLines = 4493
    ans = 0
    for _ in range(numLines):
        print(f"dial is at {cur} and ans is {ans}")
        line = input()
        left = line[0]=="L"
        num = int(line[1:])
        if left:
            

