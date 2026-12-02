###
# Checks whether the first array is a subset of the second array
#
arr1 = [2, 5, 8]
arr2 = [1, 2, 3, 5, 8, 13]

is_subset = True
for elem in arr1:
    if elem not in arr2:
        is_subset = False
        break

print("Array 1:", arr1)
print("Array 2:", arr2)
print("Is Array 1 a subset of Array 2?", is_subset)
