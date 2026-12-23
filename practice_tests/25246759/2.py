from itertools import permutations, product


def f(x, y, w, z):
    return (
    (w <= x) and (x <= y) and (y <= z)
    )

for a in product([0, 1], repeat=6):
    table = [
        (1, 0, a[0], a[1]),
        (a[2], 1, a[3], 0),
        (a[4], a[5], 0, 1)
    ]

    if len(table) == len(set(table)):
        for p in permutations("xywz"):
            if [f(**dict(zip(p, row))) for row in table] == [1, 1, 1]:
                print(p)