for r in range(1,8):
    for c in range(1,6):
        if (r==1) or (c==1) or (c==5 and r<=3) or (r==3) or (r>=4 and r-c==2):
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print()
