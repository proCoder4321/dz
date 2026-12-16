with open('17_16264.txt') as f:
    a = [int(x) for x in f]
ans=[]
maxx=0
minn=float('inf')
for j in a:
    summ=0
    for t in str(j):
        summ+=int(t)
    if len(str(j))==2 and j%summ==0:
        minn=min(minn, j)
for i in range(len(a)-1):
    t=(a[i], a[i+1])
    o=0
    for j in t:
        if j%minn==0:
            o+=1
    if o:
        ans.append(t)
        maxx=max(maxx, sum(t))
print(len(ans), maxx)