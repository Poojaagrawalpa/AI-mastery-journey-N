import pandas as pd
import numpy as np

# 1. 3 columns and 5 rows. Add a column that is the product of the first two.
df1 = pd.DataFrame(np.random.randint(1, 10, size=(5, 3)), columns=['Col1', 'Col2', 'Col3'])
print("Original DataFrame:\n", df1)

df1['Product'] = df1['Col1'] * df1['Col2']
print("\nDataFrame with Product Column:\n", df1)
print("-" * 50)

# 2. 3 columns and 4 rows. Compute row-wise and column-wise sum.
df2 = pd.DataFrame(np.random.randint(1, 10, size=(4, 3)), columns=['A', 'B', 'C'])
print("DataFrame:\n", df2)
print("\nRow-wise Sum:\n", df2.sum(axis=1))
print("\nColumn-wise Sum:\n", df2.sum(axis=0))