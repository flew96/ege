from fnmatch import fnmatch

for num in range(84318, 10**12 + 1, 84318):
    if (
        fnmatch(str(num), "5*7?") and
        len(set(str(num))) == len(str(num))
    ):
        print(num, num//84318)