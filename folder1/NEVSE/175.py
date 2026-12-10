with open('17.txt') as f:
    a = [int(x) for x in f]
ans=[]
maxx=0
for i in range(len(a)-2):
    t=(a[i], a[i+1], a[i+2])
    p=1
    for j in t:
        p*=j
    if p%7==0 and str(sum(t))[-1]=='5':
        ans.append(i)
        maxx=max(maxx, sum(t))
print(len(ans), maxx)