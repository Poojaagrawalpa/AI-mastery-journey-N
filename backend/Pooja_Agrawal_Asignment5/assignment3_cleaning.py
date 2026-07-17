import pandas as pd
import numpy as np

# 1. 3 columns, 5 rows. Introduce NaNs, fill with column mean.
df1 = pd.DataFrame(np.random.randint(1, 100, size=(5, 3)).astype(float), columns=['A', 'B', 'C'])
df1.iloc[1, 0] = np.nan
df1.iloc[3, 2] = np.nan
print("Original DataFrame with NaNs:\n", df1)

df1_filled = df1.fillna(df1.mean())
print("\nNaNs filled with Column Mean:\n", df1_filled)
print("-" * 50)

# 2. 4 columns, 6 rows. Introduce NaNs, drop those rows.
df2 = pd.DataFrame(np.random.randint(1, 100, size=(6, 4)).astype(float), columns=['A', 'B', 'C', 'D'])
df2.iloc[2, 1] = np.nan
df2.iloc[4, 3] = np.nan
print("Original DataFrame 2:\n", df2)

df2_dropped = df2.dropna()
print("\nDataFrame after dropping rows with NaNs:\n", df2_dropped)