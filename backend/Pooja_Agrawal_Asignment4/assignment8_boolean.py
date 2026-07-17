import numpy as np

# 1. Use fancy indexing to extract corners of a 5x5 array
arr1 = np.random.randint(1, 10, size=(5, 5))
print("Original Array:\n", arr1)
# Corner indices are: (0,0), (0,4), (4,0), (4,4)
rows = np.array([0, 0, 4, 4])
cols = np.array([0, 4, 0, 4])
print("Corners:", arr1[rows, cols])
print("-" * 40)

# 2. Use boolean indexing to cap elements greater than 10 to 10
arr2 = np.random.randint(1, 20, size=(4, 4))
print("Original Array:\n", arr2)
arr2[arr2 > 10] = 10
print("Modified Array (Capped at 10):\n", arr2)