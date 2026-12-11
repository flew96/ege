for a in range(0, 1000):
    flag = True
    for x in range(0, 1000):
        if not (
            (x & a != 0) <= ((x & 61 != 0) and (x & 53 != 0))
        ):
            flag = False
            break
    if flag:
        print(a)