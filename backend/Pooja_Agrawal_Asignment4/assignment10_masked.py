import numpy as np
import numpy.ma as ma

# 1. Mask elements greater than 10 and sum unmasked elements
arr1 = np.random.randint(1, 20, size=(4, 4))
print("Original Array:\n", arr1)
masked_arr1 = ma.masked_greater(arr1, 10)
print("Masked Array (Elements > 10 masked):\n", masked_arr1)
print("Sum of Unmasked Elements:", masked_arr1.sum())
print("-" * 40)

# 2. Mask diagonal elements, replace them with the mean of the unmasked elements
arr2 = np.random.randint(1, 10, size=(3, 3))
print("Original Array:\n", arr2)
# Create a mask for diagonal indices
diag_mask = np.eye(3, dtype=bool)
masked_arr2 = ma.array(arr2, mask=diag_mask)
print("Masked Array (Diagonal masked):\n", masked_arr2)

unmasked_mean = masked_arr2.mean()
print("Mean of Unmasked Elements:", unmasked_mean)
# Replace masked (diagonal) values with the calculated mean
filled_arr = masked_arr2.filled(unmasked_mean)
print("Filled Array:\n", filled_arr)