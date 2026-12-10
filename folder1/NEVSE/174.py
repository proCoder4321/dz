with open('17.txt') as f:
    a = [int(x) for x in f]
ans=[]
summ=0
minn=float('inf')
for j in a:
    summ+=j
for i in range(len(a)-2):
    t=(a[i], a[i+1], a[i+2])
    tr=[x for x in t if len(str(abs(x)))==3]
    p=1
    for j in t:
        p*=j
    if len(tr)==2 and p>summ:
        ans.append(t)
        minn=min(minn,p)
print(len(ans), abs(minn))
