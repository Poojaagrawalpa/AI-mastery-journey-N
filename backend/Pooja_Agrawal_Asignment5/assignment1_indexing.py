import pandas as pd
import numpy as np

# 1. 6x6 DataFrame filled with random integers. Set index to be the first column.
data1 = np.random.randint(1, 100, size=(6, 4))
df1 = pd.DataFrame(data1, columns=['Col1', 'Col2', 'Col3', 'Col4'])
print("Original DataFrame 1:\n", df1)

df1.set_index('Col1', inplace=True)
print("\nDataFrame 1 with Col1 as Index:\n", df1)
print("-" * 50)

# 2. DataFrame with specific columns and indices. Access row 'Y', col 'B'.
df2 = pd.DataFrame(
    np.random.randint(1, 100, size=(3, 3)), 
    index=['X', 'Y', 'Z'], 
    columns=['A', 'B', 'C']
)
print("DataFrame 2:\n", df2)
element = df2.loc['Y', 'B']
print(f"\nElement at row 'Y' and column 'B': {element}")