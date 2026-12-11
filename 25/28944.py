def isPrime(num: int):
    for i in range(2, int(num ** 0.5 + 1)):
        if num % i == 0:
            return False
    return True

limit = 0
for num in range(8_996_453, 10**8):
    for i in range(2, int(num**0.5 + 1)):
        if num % i == 0:
            if str(i).count("3") == 2 and str(num//i).count("3") == 2:
                if isPrime(i) and isPrime(num // i):
                    print(num, num // i)
                    limit += 1
    if limit == 5:
        break