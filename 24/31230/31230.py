f = open(r"/Users/bagrat/Documents/programming/ege/24/31230/24_31230 (1).txt").read()

f = f.replace("ABC", "*")

indexes = []
for i in range(len(f)):
    if f[i] == "*":
        indexes.append(i)

min_len_sub = 0
for i in range(len(indexes) - 109):
    left = indexes[i]
    right = indexes[i + 109]

    sub = f[left:right + 1]
    min_len_sub = min(min_len_sub, len(sub))

print(min_len_sub + 110 * 2)
