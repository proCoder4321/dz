with open('17.txt') as f:
    a = [int(x) for x in f]
ans=[]
maxx=0
maxsum=0
for j in a:
    if abs(j)%3==0:
        maxx=max(maxx,j)
for i in range(len(a)-1):
    t=(a[i], a[i+1])
    fl=[j for j in t if abs(j)%3==0 and j!=maxx]
    if fl:
        ans.append(t)
        maxsum=max(maxsum, sum(t))
print(len(ans), maxsum)