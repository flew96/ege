from itertools import permutations
from string import digits, ascii_uppercase

alph = digits + ascii_uppercase[:2]

def check(num: str):
    for i in alph[::2]:
        num = num.replace(i, "*")
    for i in alph[1::2]:
        num = num.replace(i, "&")

    return (
        ("**" not in num) and
        ("&&" not in num)
    )

count = 0
for num in permutations(alph, r=4):
    num = "".join(num)

    if check(num) and num[0] != "0":
        count += 1
        print(num)

print(count)