# def f19(s, step=1):
#     if (s <= 18 and step == 3):
#         return 1
#     elif (s > 18 and step == 3) or (s <= 18 and step < 3):
#         return 0
#
#     moves = [
#         f19(s-5, step+1),
#         f19(s-11, step+1),
#         f19(s//4, step+1)
#     ]
#
#     if step % 2 == 0:
#         return any(moves)
#     return any(moves)
#
# for s in range(19, 1000):
#     if f19(s):
#         print(s)

# def f20(s, step=1):
#     if (s <= 18 and step == 4):
#         return 1
#     elif (s > 18 and step == 4) or (s <= 18 and step < 4):
#         return 0
#
#     moves = [
#         f20(s-5, step+1),
#         f20(s-11, step+1),
#         f20(s//4, step+1)
#     ]
#
#     if step % 2 == 0:
#         return all(moves)
#     return any(moves)
#
# for s in range(19, 150):
#     if f20(s):
#         print(s)


#! ПЕРВЫЙ ЗАПУСК 3,5; 5; 5
def f21(s, step=1):
    if (s <= 18 and step in (3, 5)):
        return 1
    elif (s > 18 and step == 5) or (s <= 18 and step < 5):
        return 0

    moves = [
        f21(s-5, step+1),
        f21(s-11, step+1),
        f21(s//4, step+1)
    ]

    if step % 2 == 0:
        return any(moves)
    return all(moves)

for s in range(19, 1000):
    if f21(s):
        print(s)

#! ВТОРОЙ ЗАПУСК 3,; 3; 3
def f21(s, step=1):
    if (s <= 18 and step in (3,)):
        return 1
    elif (s > 18 and step == 3) or (s <= 18 and step < 3):
        return 0

    moves = [
        f21(s-5, step+1),
        f21(s-11, step+1),
        f21(s//4, step+1)
    ]

    if step % 2 == 0:
        return any(moves)
    return all(moves)

for s in range(19, 1000):
    if f21(s):
        print(s)

