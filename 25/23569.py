def isPrime(num: int):
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True



limit = 5
num = 6_086_055
while limit != 0:
    num += 1

    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            if (isPrime(i) and isPrime(num//i)
                    and str(i).count("6") == 1 and str(num//i).count("6") == 1):
                print(num, num//i)
                limit -= 1