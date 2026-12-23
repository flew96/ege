from itertools import product

num = 0
for word in product(sorted("ПОДАРКИ"), repeat=5):
    word = "".join(word)
    num += 1

    if (
        (num % 2 == 0) and
        (word[0] not in "АДИ") and
        (word.count("Р") >= 1)
    ):
        print(num, word)
        break