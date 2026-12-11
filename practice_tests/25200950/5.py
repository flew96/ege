for n in range(1, 10000):
    n2 = bin(n)[2:]

    if (n % 6 == 0):
        n2 = n2 + n2[-3:]
    else:
        n2 = n2 + bin((n%6)*2)[2:]

    r = int(n2, 2)

    if r < 370:
        print(n)