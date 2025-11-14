s={1,4,6,3,'set',2,8,9}
print(s)
print(len(s))
s.add(7)
print(s)
s1={2,9,14}
s.update(s1)
print(s)
s.remove(14) #raises error if elem not found
print(s)
s.discard(3) #no error if elem not found
print(s)
s.pop() #removes any elem
print(s)
s.clear()
print(s) #displays empty set i.e set() by removing all elem in the set
