str1=input("Enter a string:")
words=[word.lower() for word in str1.split()]
words.sort()
print("Sorted words:")
for word in words:
    print(word)
