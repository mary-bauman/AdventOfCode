from collections import Counter

with open("in.txt") as f:
    s = f.readline().strip()
    ans = 0
    roygbv = ["r", "o", "y", "g", "b", "v"]
    position = 0
    keys = [roygbv.index(c) for c in s]


    while keys:
        #select furthest key from current position
        while position in keys:
            ans += 6
            keys.remove(position)
        if keys:
            furthestKeyDistance = -1
            furthestKeyVal = "m"
            for key in keys:
                tempFurthestKeyDistance = (key - position)
                if tempFurthestKeyDistance < 0: tempFurthestKeyDistance += 6
                if tempFurthestKeyDistance> furthestKeyDistance:                    
                    furthestKeyDistance = tempFurthestKeyDistance
                    furthestKeyVal = key
            ans += furthestKeyDistance 
            position = furthestKeyVal

            keys.remove(furthestKeyVal)

    print(ans)

            