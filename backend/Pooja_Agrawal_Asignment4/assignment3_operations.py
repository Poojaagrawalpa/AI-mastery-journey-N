import numpy as np

# 1. Element-wise operations on two 3x4 arrays
a = np.random.randint(1, 10, size=(3, 4))
b = np.random.randint(1, 10, size=(3, 4))
print("Array A:\n", a)
print("Array B:\n", b)
print("Addition:\n", a + b)
print("Subtraction:\n", a - b)
print("Multiplication:\n", a * b)
print("Division:\n", a / b)
print("-" * 40)

# 2. 4x4 array (1-16), compute row-wise and column-wise sum
arr = np.arange(1, 17).reshape(4, 4)
print("Array:\n", arr)
print("Row-wise Sum:", np.sum(arr, axis=1))
print("Column-wise Sum:", np.sum(arr, axis=0))