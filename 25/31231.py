def isPrime(num: int):
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True

def check16(num: int):
    c16 = str(num).count("16") == 1
    c61 = str(num).count("61") == 1

    return (c16 + c61 == 1)

def check(num):
    for i in range(2, int(num**0.5)+1):
        if (num%i == 0):
            if isPrime(i) and isPrime(num//i) and check16(i) and check16(num//i):
                return i
    return False

for num in range(1_104_285_718, 10**11):
    res = check(num)
    if res:
        print(num, res)