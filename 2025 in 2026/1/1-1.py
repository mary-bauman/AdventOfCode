with open("in.txt") as f:
    cur = 50
    numLines = 10
    for _ in range(numLines):
        line = input()
        left = line[0]=="L"
        num = int(line[1:])
        if left: num = (99 - num)
        cur = (cur+num)%100
        print(cur)

