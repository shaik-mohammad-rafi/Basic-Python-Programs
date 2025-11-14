n=int(input("Enter the position: "))
if n==0:
    print("invalid input")
elif n==1:
    print(0)
elif n==2:
    print(1)
else:
    a=0
    b=1
    for i in range(2,n):
        c=a+b
        a=b
        b=c
print(b)
