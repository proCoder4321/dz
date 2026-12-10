max0=0
def pt(n):
    s=''
    while n:
        s=str(n%5)+s
        n//=5
    return s
for x in range(1, 2006):
    a = 5**150+5**98-x
    b=pt(a)
    max0=max(max0, b.count('0'))
    if b.count('0')==max0:
        print(x)
