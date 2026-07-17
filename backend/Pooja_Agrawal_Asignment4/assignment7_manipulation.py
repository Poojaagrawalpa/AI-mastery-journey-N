import numpy as np

# 1. Reshape 3x3 array (1-9) to (1, 9) and then to (9, 1)
arr1 = np.arange(1, 10).reshape(3, 3)
print("Original 3x3:\n", arr1)
reshaped_row = arr1.reshape(1, 9)
print("Reshaped to (1, 9):\n", reshaped_row)
reshaped_col = arr1.reshape(9, 1)
print("Reshaped to (9, 1):\n", reshaped_col)
print("-" * 40)

# 2. Flatten a 5x5 array and reshape it back to (5, 5)
arr2 = np.random.randint(1, 10, size=(5, 5))
print("Original 5x5:\n", arr2)
flattened = arr2.flatten()
print("Flattened:\n", flattened)
restored = flattened.reshape(5, 5)
print("Restored 5x5:\n", restored)