with open('17_15333.txt') as f:
    a = [int(x) for x in f]
ans=[]
maxx=0
for j in a:
    if j%19==0:
        maxx=max(maxx,j)
maxsum=0
for i in range(len(a)-1):
    t=(a[i], a[i+1])
    o=0
    for j in t:
        if j>maxx:
            o+=1
    if o:
        ans.append(t)
        maxsum=max(maxsum, sum(t))
print(len(ans), maxsum)