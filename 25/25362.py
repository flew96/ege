def check(num: int):
    res = set()
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            if (
                    (i % 100 == 11 )and
                    (i != 11)
            ):
                res.add(i)
            if (
                ((num//i) % 100 == 11) and
                    ((num//i) != 11)
            ):
                res.add(num//i)
    if len(res) > 0:
        return min(res)
    return 0

num = 1350050
limit = 5
while limit != 0:
    num += 1

    if check(num):
        print(num, check(num))
        limit -= 1