import itertools as t
a = sorted('КОЛУН')
sgl='КЛН'
gl='ОУ'
sp = sorted([x for x in t.product(a, repeat=5)])
ans=0
for x in sp:
    x=''.join(x)
    fl=True
    for i in range(len(x)-1):
        if x[i] in sgl and x[i+1] in sgl:
            fl=False
        elif x[i] in gl and x[i+1] in gl:
            fl=False
    if fl:
        ans+=1
print(ans)