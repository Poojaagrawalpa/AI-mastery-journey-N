import numpy as np

# 1. 5x5 array with random integers (1-20), replace 3rd column with 1
arr1 = np.random.randint(1, 21, size=(5, 5))
print("Original Array 1:\n", arr1)
arr1[:, 2] = 1  # 3rd column is at index 2
print("Modified Array 1:\n", arr1)
print("-" * 40)

# 2. 4x4 array (1-16), replace diagonal with 0
arr2 = np.arange(1, 17).reshape(4, 4)
print("Original Array 2:\n", arr2)
np.fill_diagonal(arr2, 0)
print("Modified Array 2:\n", arr2)