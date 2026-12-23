from sys import setrecursionlimit

setrecursionlimit(30000)

def f(n):
    if n == 1:
        return 1
    elif n > 1:
        return (
            n*f(n-1)
        )

print(
    (f(3027) + 9*f(3026))/f(3025)
)