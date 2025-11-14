str1="Care"
str2="Race"
str1=str1.lower()
str2=str2.lower()
sorted_str1=sorted(str1)
sorted_str2=sorted(str2)
if len(str1)==len(str2):
    if sorted_str1==sorted_str2:
        print("Yes, Anagram")
    else:
        print("No, Not Anagram")
else:
    print("No, Not Anagram")
    
