n=int(input("Enter a number: "))
if n==0 or n==1:
    print("Not a prime")
elif n>1:
    for i in range(2,n):
        if (n%i)==0:
            print("Not a prime")
            break
    else:
        print("It is prime")
else:
    print()
