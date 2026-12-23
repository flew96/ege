from fnmatch import fnmatch

for num in range(2027, 10**8, 2027):
    if fnmatch(str(num), "4?0*7?3"):
        print(num, num//2027)