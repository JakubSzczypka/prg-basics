###
# Transposes matrices
#
def transpose_matrix(m):
    # Handle 1D list as a single-row matrix
    if not isinstance(m[0], list):
        m = [m]
    rows = len(m)
    cols = len(m[0])
    return [[m[r][c] for r in range(rows)] for c in range(cols)]

def print_matrix(m):
    for row in m:
        print(" ".join(str(x) for x in row))

m1 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

m2 = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 0]
]

m3 = [5, 6, 7, 8]

for idx, mat in enumerate([m1, m2, m3], 1):
    print(f"Matrix {idx} transposed:")
    print_matrix(transpose_matrix(mat))
    print()
