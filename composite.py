n=int(input())
if n==0:
    print("Not a composite")
elif n>=1:
    for i in range(2,n):
        if n%i==0:
            print("Composite")
            break
    else:
        print("Not a composite")
else:
    print()
