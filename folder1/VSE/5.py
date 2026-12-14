minn=float('inf')
for n in range(1, 1000):
    r = bin(n)[2:]
    if len(r)%2==0:
        r+='1'
    else:
        r='1'+r+'0'
    r=int(r, 2)
    if r>666:
        minn=min(minn, r)
print(minn)