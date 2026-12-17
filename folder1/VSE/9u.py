with open('9.txt') as r:
    sp = [[int(x) for x in line.split()] for line in r]
ans = 0
for line in sp:
    npv=[x for x in line if line.count(x)==1]
    summ=3*(min(line)+max(line))
    if summ>=2*(sum(line)-min(line)-max(line)) and len(npv)==len(line):
        ans+=1
print(ans)