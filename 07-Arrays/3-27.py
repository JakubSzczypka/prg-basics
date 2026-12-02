###
# Prints a 2x4 2D array in rows and columns
#
arr = [
    [1, 2, 3, 4],
    [5, 6, 7, 8]
]

for row in arr:
    for val in row:
        print(val, end=" ")
    print()
