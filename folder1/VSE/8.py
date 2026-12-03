import itertools as t
a = sorted('АЛГОРИТМ')
sp = sorted([x for x in t.product(a, repeat=4)])
k=0
for x in sp:
    k+=1
    if x[-1]=='М' and x[-2]=='И':
        print(k)
