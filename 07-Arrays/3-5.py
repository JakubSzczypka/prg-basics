###
# Finds maximum and minimum without built-in min/max functions
#
arr = [-15, 8, -31, 47, -2, 19]

min_val = arr[0]
max_val = arr[0]

for num in arr:
    if num < min_val:
        min_val = num
    if num > max_val:
        max_val = num

print("Array:", arr)
print("Minimum:", min_val)
print("Maximum:", max_val)
