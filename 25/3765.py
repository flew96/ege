def check(num: int):
    dels = set()
    for i in range(1, int(num**0.5)+1):
        if num % i == 0:
            if i % 2 == 0:
                dels.add(i)
            if (num//i) % 2 == 0:
                dels.add(num//i)

    if (len(dels) % 2 == 1):
        return len(dels)
    return 0

def count_2(num: int):
    count = 0
    while num%2 == 0:
        num //= 2
        count += 1
    return count

limit = 5
num = 1_850_000_000
while limit != 0:
    num += 1

    if (count_2(num)%2 == 1) and check(num):
        print(num - 1_850_000_000, check(num))
        limit -= 1