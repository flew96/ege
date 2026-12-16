def isPrime(num: int):
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True

def m(num: int):
    res = set()
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            if isPrime(i):
                res.add(i)
            if isPrime(num//i):
                res.add(num//i)

    if len(res):
        return max(res) + min(res)
    return 0


limit = 5
num = 11_780_293_334
while limit != 0:
    num += 1

    a = m(num)
    if (
        a > 85000 and
        isPrime(a) and
        "67" in str(a)
    ):
        print(num, a)
        limit -= 1