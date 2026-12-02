###
# Prints all unique elements in an array
#
arr = [2, 3, 2, 5, 8, 1, 9, 8]
unique = [x for x in arr if arr.count(x) == 1]

print("Array:", *arr)
print("Unique elements:", *unique)
