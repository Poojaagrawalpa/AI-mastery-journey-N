import numpy as np

# 1. Add 1D array of shape (3,) to each row of a 3x3 2D array
arr_2d = np.random.randint(1, 10, size=(3, 3))
arr_1d_row = np.array([1, 2, 3])
print("2D Array:\n", arr_2d)
print("1D Row Array:", arr_1d_row)
print("Result of Row Addition:\n", arr_2d + arr_1d_row)
print("-" * 40)

# 2. Subtract 1D array of shape (4,) from each column of a 4x4 2D array
arr_4x4 = np.random.randint(1, 10, size=(4, 4))
arr_1d_col = np.array([1, 2, 3, 4])
print("4x4 Array:\n", arr_4x4)
print("1D Col Array:", arr_1d_col)
# Reshape (4,) to (4, 1) so it subtracts from each column properly
print("Result of Column Subtraction:\n", arr_4x4 - arr_1d_col.reshape(4, 1))