import itertools as t
a = sorted('КИДАЛА')
sp = sorted([x for x in t.permutations(a, r=5)])
ans=0
for x in sp:
    x=''.join(x)
    if 'АА' not in x:
        ans+=1
print(ans)
