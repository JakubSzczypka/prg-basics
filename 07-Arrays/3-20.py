###
# Counts elements greater than user-entered threshold
#
arr = [2.5, 7.1, 4.0, 9.8, 1.2, 6.4, 8.3]
threshold = float(input("Enter a number: "))

count = 0
for num in arr:
    if num > threshold:
        count += 1

print("Array:", arr)
print(f"Number of elements greater than {threshold}: {count}")
