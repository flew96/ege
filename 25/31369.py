def p(x):
    for i in range(2,int(x**0.5)+1):
        if x%i==0:
            return [i]+p(x//i)
    return [x]

for x in range(2_726_695_892,2_800_000_000):
    d = p(x)
    if len(d)==2 and str(d[0]).count('67')==1 and str(d[1]).count('67')==1:
        print(x,min(d))