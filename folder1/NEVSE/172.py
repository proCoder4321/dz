with open('17.txt') as f:
    a = [int(x) for x in f]
ans=[]
for i in range(len(a)):
    #t=(a[i], a[i+1])
    if i//100%10+i%10>=15 and i%3!=0 and i%4!=0 and i%7!=0:
        ans.append(i)
print(min(ans), sum(ans))