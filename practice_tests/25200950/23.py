from sys import setrecursionlimit

def f(start, stop):
    if start == stop:
        return 1
    elif start > stop or start == 16:
        return 0

    moves = [
        f(start+1, stop),
        f(start*2, stop),
        f(start*3, stop)
    ]

    return sum(moves)

print(f(2, 47))