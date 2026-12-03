with open('9.txt') as r:
    sp = [[int(x) for x in line.split()] for line in r]
ans = 0
for line in sp:
    #npv = [x for x in line if len(set(line)==len(line))]
    chet = [x for x in line if x%2==0]
    nchet = [x for x in line if x%2==1]
    if len(chet)>len(nchet) and sum(chet)<sum(nchet) and len(set(line))==len(line):
        ans+=1
print(ans)