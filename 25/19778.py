def isPrime(num: int):
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True


def f(num: int):
    sum_of_dels = 0
    amount_of_dels = 0
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            if isPrime(i):
                sum_of_dels += i
                amount_of_dels += 1
            if isPrime(num//i):
                sum_of_dels += num//i
                amount_of_dels += 1

    if amount_of_dels == 0:
        return 0
    return int(sum_of_dels/amount_of_dels)

limit = 5
num = 9_500_000
while limit != 0:
    num += 1
    a = f(num)

    if (
        a != 0 and
        a % 813 == 0
    ):
        print(num, a)
        limit -= 1