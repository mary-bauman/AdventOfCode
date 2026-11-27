with open("in.txt") as f:
    cur = 50
    numLines = 10
    numLines = 4493
    ans = 0
    for _ in range(numLines):
        line = input()
        left = line[0]=="L"
        num = int(line[1:])
        if left: num = (100 - num)
        cur += num
        cur%=100
        if cur == 0:
            ans += 1
    #     print(cur, ans)
    # print(cur)
    print(ans)

