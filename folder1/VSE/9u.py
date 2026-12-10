with open('9.txt') as r:
    sp = [[int(x) for x in line.split()] for line in r]
ans = 0
for line in sp:
    pv3=set([x for x in line if line.count(x)==3])
    pv2=set([x for x in line if line.count(x)==2])
    npv=[x for x in line if line.count(x)==1]
    fl = sum(pv3)+sum(pv2)>=sum(npv)
    f2=len(pv3)==1 and len(pv2)==1 and len(npv)==2
    if fl and f2:
        ans+=1
print(ans)