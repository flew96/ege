f = open(r"C:\Users\gevor\Documents\programming\ege\practice_tests\25246759\17\17 (2).txt")

data = [int(i) for i in f]

min_el = 100000
for i in data:
    min_el = min(i, min_el)

count = 0
min_sum = 1000000
for i in range(len(data) - 1):
    row = data[i:i+2]
    flag = False

    for j in row:
        if j % 29 == min_el:
            flag = True

    if flag:
        count += 1
        min_sum = min(sum(row), min_sum)

print(count, min_sum)