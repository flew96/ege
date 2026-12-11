f = open(r"/Users/bagrat/Documents/programming/ege/practice_tests/25200950/17/17 (3).txt")

data = [int(i) for i in f]

max_el_37 = -10**6
for i in data:
    if (i % 100 == 37):
        max_el_37 = max(i, max_el_37)

def check(row: list):
    flag = True
    for i in row:
        if 1000 <= i <= 9999:
            flag = False

    return (
        flag and
        sum(row) > max_el_37
    )

count = 0
max_sum = 0
for i in range(len(data)-2):
    row = data[i:i+3]

    if check(row):
        count += 1
        max_sum = max(max_sum, sum(row))

print(count, max_sum)