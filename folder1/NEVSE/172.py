with open('17.txt') as f:
    a = [int(x) for x in f]
ans = []
for x in a:
    f1 = (x%10)+((x//10)%10)>=15
    f2 = (x%3!=0)and(x%4!=0)and(x%7!=0)
    if f1 and f2:
        ans.append(x)
print(min(ans), sum(ans))