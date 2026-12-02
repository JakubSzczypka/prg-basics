###
# Replaces the main diagonal of a square matrix with 1
#
matrix = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]

for i in range(len(matrix)):
    matrix[i][i] = 1

for row in matrix:
    for val in row:
        print(val, end=" ")
    print()
