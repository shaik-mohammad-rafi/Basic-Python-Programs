my_str=input("Enter any string:")
words=[word.lower() for word in my_str.split()]
words.sort()
print("Sorted order")
for word in words:
    print(word)
