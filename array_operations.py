
arr = [10, 20, 30, 40, 50]

# Display Array
print("Array:", arr)

# Insert Element
arr.append(60)
print("After Insert:", arr)

# Delete Element
arr.remove(30)
print("After Delete:", arr)

# Update Element
arr[0] = 100
print("After Update:", arr)

# Search Element
if 40 in arr:
    print("Element Found")
else:
    print("Element Not Found")
