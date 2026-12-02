def isPrime(num: int):
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True


for num in range(1_103_285_718, 10**11):
    for i in range(2, int(num**0.5)+1):
        if num%i == 0:
            if isPrime(num//i) and isPrime(i):
                if str(num//i).count("16") == 1 and str(i).count("16") == 1:
                    print(num, i)
                    break   