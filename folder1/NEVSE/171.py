with open('17_11236.txt') as f:
    a = [int(x) for x in f]
ans=[]
maxsum=0
minn=float('inf')
maxx=float('-inf')
for j in a:
    if len(str(abs(j)))==2:
        minn=min(minn, j)
minn=minn**2
for j in a:
    if len(str(abs(j)))==4:
        if abs(j)%10==1:
            maxx=max(maxx, j)
for i in range(len(a)-2):
    t=(a[i], a[i+1], a[i+2])
    o=0
    p=1
    summ=0
    for j in t:
        summ+=abs(j)
    for j in t:
        if j>minn:
            o+=1
    for i in t:
        p*=abs(i)
    if o==2 and p%maxx==0:
        ans.append(t)
        maxsum=max(maxsum,summ)
print(len(ans), maxsum)