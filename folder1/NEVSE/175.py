with open('17.txt') as f:
    a = [int(x) for x in f]
ans=0
maxx=0
for i in range(len(a)-2):
    t=(a[i], a[i+1], a[i+2])
    pr=1
    for j in t:
        pr*=j
    if j%7==0 and str(sum(t))[-1]=='7':
        ans+=1
        if sum(t)>maxx:
            maxx=sum(t)
print(ans, maxx)