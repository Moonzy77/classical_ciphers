for a in range (1,10):
    for b in range(1,10):
        for a1 in range(1,10):
            for b1 in range(1,10):
                if (a*13+b)%33 == 25 and (a1*15+b1)%33 == 2:
                    print(a,b,'','',a1,b1)
