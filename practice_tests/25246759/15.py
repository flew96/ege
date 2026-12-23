def del_(n, m):
    return (n % m == 0)

def b(x):
    return 94 <= x <= 129

for a in range(1, 10000):
    flag = True
    for x in range(1, 1000):
        if not (
            del_(x, a) or (b(x) <= (not del_(x, 12)))
        ):
            flag = False
            break
    if flag:
        print(a)