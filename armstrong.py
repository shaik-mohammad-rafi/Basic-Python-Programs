n=int(input())
s=0
t=n
while n>0:
    r=n%10
    s=s+(r**3)
    n=n//10
if s==t:
    print("It is armstrong number")
else:
    print("It is not armstrong number")
