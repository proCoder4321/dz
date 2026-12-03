with open('17.txt') as f:
    a = [int(x) for x in f]
ans=0
summ=[]
minn=float('inf')
for i in a:
    if len(str(abs(i)))==4:
        summ.append(i)
summ=sum(summ)
for i in range(len(a)-2):
    t=(a[i], a[i+1], a[i+2])
    s=0
    p1=1
    for j in t:
        p1*=j
        if len(str(abs(j)))==3:
            s+=1
    if s==2:
        if p1>summ:
            ans+=1
        if p1<minn:
            minn=p1
print(ans, abs(minn))