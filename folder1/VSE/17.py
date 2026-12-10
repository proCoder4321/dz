with open('17.txt') as f:
    a = [int(x) for x in f]
ans=[]
minn=float('inf')
for i in range(len(a)-1):
    t=(a[i], a[i+1])
    p=1
    for j in t:
        p*=j
    f1=abs(p)%2!=0
    f2=(sum(t)//2)%7==0
    o=sum(t)//2
    if f1 and f2:
        ans.append(t)
        minn=min(minn,o)
print(len(ans), minn)