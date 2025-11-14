n=input()
s=0
p=1
for i in n:
    s=s+int(i)
    p=p*int(i)
if s==p:
    print("Spy number")
else:
    print("Not a spy number")
