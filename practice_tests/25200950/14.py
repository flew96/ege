min_count = 10**6
for x in range(1, 2027):
    count = 0
    num = (
        8**2026 + 8**120 - x
    )

    while num > 0:
        if num%15 == 0:
            count += 1
        num //= 15
    min_count = min(min_count, count)

print(min_count)