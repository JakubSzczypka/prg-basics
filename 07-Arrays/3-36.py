###
# Converts 2D array into 1D array
#
def flatten_2d(arr):
    result = []
    for row in arr:
        for val in row:
            result.append(val)
    return result

a1 = [
    [2, 3],
    [1, 5]
]

a2 = [
    [5, 0, 3, 7, 5],
    [9, 0, 9, 1, 2]
]

a3 = [
    [2, 1],
    [3, 5],
    [7, 4],
    [2, 6]
]

for idx, arr in enumerate([a1, a2, a3], 1):
    print(f"Array {idx} (1D):", flatten_2d(arr))
