with open('17.txt') as f:
    a = [int(x) for x in f]
summ = []
maxx=0
for x in a:
    if x%6==0:
        summ.append(x)
summ= min(summ)
ans=0
for i in range(len(a)-1):
    t=(a[i], a[i+1])
    if t[0]%summ==0 and t[1]%summ==0:
        ans+=1
        if sum(t)>maxx:
            maxx=sum(t)
print(ans, maxx)