for r in range(1,6):
    for c in range(1,6):
        if r==c:
            print('*',end='  ')
        elif c>r:
            print('r',end='  ')
        else:
            print('m',end=' ')
    print()
