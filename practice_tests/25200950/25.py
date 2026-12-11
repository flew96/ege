def isPrime(num: int):
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True

limit = 5
for num in range(7350000, 10**7):
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            if str(num//i).count("9") == 1 and str(i).count("9") == 1:
                if isPrime(num//i) and isPrime(i):
                    print(num, num//i)
                    limit -= 1
                    if limit == 0:
                        exit()