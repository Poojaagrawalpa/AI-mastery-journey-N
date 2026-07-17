import numpy as np

# 1. 6x6 array (1-36), extract 3rd to 5th rows & 2nd to 4th columns
arr1 = np.arange(1, 37).reshape(6, 6)
print("Original Array:\n", arr1)
# Slicing is [start_row:end_row, start_col:end_col] (exclusive of end)
sub_arr = arr1[2:5, 1:4]
print("Sub-array (Rows 3-5, Cols 2-4):\n", sub_arr)
print("-" * 40)

# 2. 5x5 array, extract border elements
arr2 = np.random.randint(1, 10, size=(5, 5))
print("Original Array:\n", arr2)
# Create a mask for borders
mask = np.ones((5, 5), dtype=bool)
mask[1:-1, 1:-1] = False
print("Border Elements:\n", arr2[mask])