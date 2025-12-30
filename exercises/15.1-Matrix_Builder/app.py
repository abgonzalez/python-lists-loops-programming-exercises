# Your code here
def matrix_builder(dimension):
    matrix = []
    for i in range(dimension):
        row = []
        for j in range(dimension):
            row.append(1)
        matrix.append(row)
    return matrix

print(matrix_builder(3))
print(matrix_builder(5))