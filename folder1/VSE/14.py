for x in range(0, 17):
    a = 1*17**3+0+x*17+0
    b = 15*17**4+0+x*17**2+15*17+15
    s = a+b
    if s%13==0:
        print(s//13)
        break