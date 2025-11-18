def counting(x):    
    padded = str(x).zfill(4)
    u = padded[-1]
    d = padded[-2]
    c = padded[-3]
    m = padded[-4]
    count = int(u)**4 + int(d)**4  + int(c)**4 + int(m)**4
    if (x == count):
        print("FOUND!!!")
    else:
        print(count)

for x in range(1,10000,1):
    padded = str(x).zfill(4)
    u = padded[-1]
    d = padded[-2]
    c = padded[-3]
    m = padded[-4]
    count = int(u)**4 + int(d)**4  + int(c)**4 + int(m)**4
    if (count == x):
        print(" {x} FOUND!!!",x )

    