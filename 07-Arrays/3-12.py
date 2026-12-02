###
# Bubble sort on three arrays
#
def bubblesort(array):
    arr = array.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

a1 = [64, 34, 25, 12, 22, 11, 90]
a2 = [5, -2, 10, 0, -8, 3]
a3 = [100, 50, 25, 75, 10]

for arr in [a1, a2, a3]:
    print("Original:", arr, "-> Sorted:", bubblesort(arr))
