start=int(input("Enter starting value: "))
end=int(input("Enter ending value: "))
a=0
b=1
for i in range(end+1):
    if a>=start and a<=end:
        print(a,end=" ")
    a,b=b,a+b
