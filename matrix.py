test_list=[["gfg","good"],["is","for"],["best"]]
print("The original list:"+str(test_list))
res=[]
n=0
while n!=len(test_list):
    temp=""
    for idx in test_list:
        try:
            temp=temp+idx[n]
        except IndexError:
            pass
    if temp:
        res.append(temp)
    n=n+1
print("List after column concatenation:"+str(res))
