import numpy as np

matrix_a = np.array([
    [1, 2],
    [3, 4]
])

matrix_b = np.array([
    [5, 6],
    [7, 8]
])

print("Matrix A:")
print(matrix_a)

print("\nMatrix B:")
print(matrix_b)

addition = matrix_a + matrix_b

print("\nAddition Result:")
print(addition)

multiplication = np.dot(matrix_a, matrix_b)

print("\nMultiplication Result:")
print(multiplication)

transpose_a = matrix_a.T

print("\nTranspose of Matrix A:")
print(transpose_a)

scaled_matrix = matrix_a * 2

print("\nScaled Matrix A (x2):")
print(scaled_matrix)

squared_matrix = np.square(matrix_a)

print("\nSquared Matrix A:")
print(squared_matrix)