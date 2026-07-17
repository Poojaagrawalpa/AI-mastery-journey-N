import pandas as pd
import numpy as np

# 1. Apply function that doubles values of the DataFrame
df1 = pd.DataFrame(np.random.randint(1, 10, size=(5, 3)), columns=['A', 'B', 'C'])
print("Original DataFrame:\n", df1)

df1_doubled = df1.map(lambda x: x * 2)  # In older pandas versions use applymap()
print("\nDoubled DataFrame:\n", df1_doubled)
print("-" * 50)

# 2. Lambda function to create a new column that is the sum of existing columns
df2 = pd.DataFrame(np.random.randint(1, 10, size=(6, 3)), columns=['X', 'Y', 'Z'])
print("Original DataFrame 2:\n", df2)

df2['Total_Sum'] = df2.apply(lambda row: row['X'] + row['Y'] + row['Z'], axis=1)
print("\nDataFrame with Row Sums:\n", df2)