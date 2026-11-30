with open("in.txt") as f:
    cur = 50
    numLines = 10
    numLines = 4493
    ans = 0
    for _ in range(numLines):
        # print(f"dial is at {cur} and ans is {ans}")
        line = input()
        left = line[0]=="L"
        num = int(line[1:])
        # if cur==0: ans+=1
        if left:
            if cur == 0: ans -= 1
            cur -= num
            while cur < 0:
                cur += 100
                ans += 1
            if cur == 0: ans += 1
        else:
            cur += num
            while cur >=100:
                cur -= 100
                ans += 1
        # print("rotated", "left" if left else "right", num, "to", cur, "and ans is", ans)
        # print()
    print(ans)

