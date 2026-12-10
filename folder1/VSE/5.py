for n in range(1, 1000):
    r = bin(n)[2:]
    for i in range(2):
        if r.count('0')<r.count('1'):
            r+='0'
        else:
            r = '11'+r
    r= int(r,2)
    if r>500:
        print(n)
        break