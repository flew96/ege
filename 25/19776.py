def isPrime(num: int):
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True

def m(num: int):
    res = []
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            if isPrime(i):
                res.append(i)
            if isPrime(num//i):
                res.append(num//i)

    if len(res) == 0:
        return 0
    return max(res) + min(res)

limit = 6
num = 23_600_000
while limit:
    num += 1
    a = m(num)

    if a%213 == 171:
        print(num, a)
        limit -= 1