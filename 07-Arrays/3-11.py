###
# Prints numbers from first array not present in second array
#
arr1 = [4, 36, 12, 28, 9, 44, 5]
arr2 = [5, 1, 36]

print("Elements in arr1 not in arr2:", end=" ")
for num in arr1:
    if num not in arr2:
        print(num, end=" ")
print()
