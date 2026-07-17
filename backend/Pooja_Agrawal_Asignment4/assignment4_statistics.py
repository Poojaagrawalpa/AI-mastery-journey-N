import numpy as np

# 1. 5x5 array, compute statistics
arr1 = np.random.randint(1, 50, size=(5, 5))
print("Array:\n", arr1)
print("Mean:", np.mean(arr1))
print("Median:", np.median(arr1))
print("Std Dev:", np.std(arr1))
print("Variance:", np.var(arr1))
print("-" * 40)

# 2. 3x3 array (1-9), normalize (mean=0, std=1)
arr2 = np.arange(1, 10).reshape(3, 3).astype(float)
print("Original Array:\n", arr2)
normalized = (arr2 - np.mean(arr2)) / np.std(arr2)
print("Normalized Array:\n", normalized)