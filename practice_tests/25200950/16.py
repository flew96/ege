from sys import setrecursionlimit

setrecursionlimit(100000)

def f(n):
    if n >= 16:
        return (
            f(n-5)*(n+9)
        )
    elif n < 16:
        return 5*n + 1

print(
    (f(243659)//552 + 35*f(253967))//f(253962)
)