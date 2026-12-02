###
# Calculates arithmetic mean using a for loop
#
arr = [15, 8, 31, 47, 2, 19]
total = 0

for num in arr:
    total += num

mean = total / len(arr)
print("Array:", arr)
print(f"Arithmetic mean: {mean:.2f}")
