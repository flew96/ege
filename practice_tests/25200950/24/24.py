f = open(r"/Users/bagrat/Documents/programming/ege/practice_tests/25200950/24/24 (2).txt").read()

indexes = []
for i in range(len(f)):
    if f[i] == "Y":
        indexes.append(i)


min_len_s = 10**6
for i in range(len(indexes)-269):
    left = indexes[i]
    right = indexes[i+269]

    s = f[left:right+1]
    min_len_s = min(len(s), min_len_s)

print(min_len_s)