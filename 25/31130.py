def isPrime(num: int):
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True

def check(num: int):
    for i in range(2, int(num**0.5)+1):
        if (num%i == 0):
            if (str(i).count("67") == 1) and (str(num//i).count("67") == 1) and isPrime(i) and isPrime(num//i):
                return True, i
    return False, 0


limit = 5
for num in range(2_626_695_892, 10**11):
    res, delitel = check(num)
    if res:
        print(num, delitel)
        limit -= 1
        if (limit == 0):
            break

