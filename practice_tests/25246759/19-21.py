# def f19(s1, s2, step=1):
#     if (s1 + s2 >= 149 and step == 3):
#         return 1
#     elif (s1 + s2 < 149 and step == 3) or (s1 + s2 >= 149 and step < 3):
#         return 0
#
#     moves = [
#         f19(s1+4, s2, step+1),
#         f19(s1, s2+4, step+1),
#         f19(s1*3, s2, step+1),
#         f19(s1, s2*3, step+1)
#     ]
#
#     if step % 2 == 0:
#         return any(moves)
#     return any(moves)
#
# for s2 in range(1, 138):
#     if f19(11, s2):
#         print(s2)


# def f20(s1, s2, step=1):
#     if (s1 + s2 >= 149 and step == 4):
#         return 1
#     elif (s1 + s2 < 149 and step == 4) or (s1 + s2 >= 149 and step < 4):
#         return 0
#
#     moves = [
#         f20(s1+4, s2, step+1),
#         f20(s1, s2+4, step+1),
#         f20(s1*3, s2, step+1),
#         f20(s1, s2*3, step+1)
#     ]
#
#     if step % 2 == 0:
#         return all(moves)
#     return any(moves)
#
# for s2 in range(1, 138):
#     if f20(11, s2):
#         print(s2)

def f21(s1, s2, step=1):
    if (s1 + s2 >= 149 and step in (3,)):
        return 1
    elif (s1 + s2 < 149 and step == 3) or (s1 + s2 >= 149 and step < 3):
        return 0

    moves = [
        f21(s1+4, s2, step+1),
        f21(s1, s2+4, step+1),
        f21(s1*3, s2, step+1),
        f21(s1, s2*3, step+1)
    ]

    if step % 2 == 0:
        return any(moves)
    return all(moves)

for s2 in range(1, 138):
    if f21(11, s2):
        print(s2)