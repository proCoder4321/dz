for n in range(2, 100):
    r = bin(n)[2:]
    for i in range(3):
        if r.count('1')==r.count('0'):
            r =r+r[-1]
        elif r.count('1')>r.count('0'):
            r=r+'0'
        else:
            r=r+'1'
    r=int(r, 2)
    if r%4==0 and r%8!=0:
        print(n)