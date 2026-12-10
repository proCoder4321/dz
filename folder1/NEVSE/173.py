with open('17.txt') as f:
    a = [int(x) for x in f]
ans=[]
min1=float('inf')
maxx=0
for i in a:
    if i%6==0:
        min1=min(min1,i)
for i in range(len(a)-1):
    t=(a[i], a[i+1])
    if a[i]%min1==0 and a[i+1]%min1==0:
        ans.append(t)
        maxx=max(maxx, sum(t))
print(len(ans), maxx)