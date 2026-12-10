with open('17.txt') as f:
    a = [int(x) for x in f]
ans=[]
mzx=0
maxx=0
minn=float('inf')
for i in a:
    if i%10==4:
        mzx=max(mzx,i)
        minn=min(minn,i)
aaa=mzx+minn
for i in range(len(a)-1):
    t=(a[i], a[i+1])
    if sum(t)>aaa:
        ans.append(t)
        maxx=max(maxx, sum(t))
print(len(ans), maxx)
