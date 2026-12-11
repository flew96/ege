# def f19(s, step=1):
#     if (s >= 2163 and step == 3):
#         return 1
#     elif (s < 2163 and step == 3) or (s >= 2163 and step < 3):
#         return 0

#     moves = [
#         f19(s+1, step+1),
#         f19(s*3, step+1)
#     ]

#     if step % 2 == 0:
#         return any(moves)
#     return all(moves)

# for s in range(1, 2163):
#     if f19(s):
#         print(s)

def f20(s, step=1):
    if (s >= 2163 and step in (3, 5)):
        return 1
    elif (s < 2163 and step in (3, 5)) or (s >= 2163 and step in (1, 2, 4)):
        return 0

    moves = [
        f20(s+1, step+1),
        f20(s*3, step+1)
    ]

    if step % 2 == 0:
        return any(moves)
    return all(moves)

for s in range(1, 2163):
    if f20(s):
        print(s)