def check(num: int):
    res = set()
    num = clean_even_del(num)

    if num**0.5 != int(num**0.5):
        return False

    for i in range(1, int(num**0.5) + 1):
        if num % i == 0:
            res.add(i)
            res.add(num//i)

    res1 = set()
    for i in res:
        if (i % 2 == 1):
            res1.add(i)

    if len(res1) == 5:
        return (max(res1))
    return 0

def clean_even_del(num: int):
    while (num % 2 == 0):
        num //= 2
    return num

for num in range(55_000_000, 60_000_001):
    max_del = check(num)

    if max_del:
        print(num, max_del)