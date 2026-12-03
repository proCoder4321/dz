with open('17.txt') as f:
    a = [int(x) for x in f]
summ = []
maxx=0
for x in a:
    if str(x)[-1]=='4':
        summ.append(x)
summ= min(summ)+max(summ)
ans=0
for i in range(len(a)-1):
    t=(a[i], a[i+1])
    if sum(t)<summ:
        ans+=1
        if sum(t)>maxx:
            maxx=sum(t)
print(ans, maxx)
