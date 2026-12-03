with open('17.txt') as f:
    a = [int(x) for x in f]
max17 = max(x for x in a if x % 100 ==17)
ans=[]
for i in range(len(a)-2):
    t=(a[i], a[i+1], a[i+2])
    f1=sum(1000<=x<=9999 for x in t)==2
    f2 = len([x for x in t if x%5==0])>=1
    f3=sum(t)>max17
    if f1 and f2 and f3:
        ans.append(sum(t))
print(len(ans), max(ans))