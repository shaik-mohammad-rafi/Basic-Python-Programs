arr = [12, 45, 67, 89, 23, 90, 34]
largest = arr[0]
for num in arr:
    if num > largest:
        largest = num

print("The largest element is:", largest)
