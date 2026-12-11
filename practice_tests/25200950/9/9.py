f = open(r"/Users/bagrat/Documents/programming/ege/practice_tests/25200950/9/9")

data = [
    [int(i) for i in row.split()]for row in f
]

def check(row: list):
    uniq = []
    repeatable = []

    for i in row:
        if row.count(i) == 1:
            uniq.append(i)
        else:
            repeatable.append(i)

    return (
    (len(repeatable) == 3) and
    (max(row) in uniq)
    )

count = 0
for row in data:
    if check(row):
        count += 1

print(count)