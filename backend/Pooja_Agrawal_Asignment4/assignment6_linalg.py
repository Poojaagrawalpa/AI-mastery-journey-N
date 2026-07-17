import numpy as np

# 1. Determinant, Inverse, and Eigenvalues of a 3x3 matrix
matrix = np.array([[2, 1, 3], [1, 0, 2], [3, 2, 1]])
print("Matrix:\n", matrix)
print("Determinant:", np.linalg.det(matrix))
print("Inverse:\n", np.linalg.inv(matrix))
eigenvalues, eigenvectors = np.linalg.eig(matrix)
print("Eigenvalues:", eigenvalues)
print("-" * 40)

# 2. Matrix multiplication: (2, 3) x (3, 2)
m1 = np.random.randint(1, 5, size=(2, 3))
m2 = np.random.randint(1, 5, size=(3, 2))
print("Matrix 1:\n", m1)
print("Matrix 2:\n", m2)
print("Multiplication Result:\n", np.dot(m1, m2))