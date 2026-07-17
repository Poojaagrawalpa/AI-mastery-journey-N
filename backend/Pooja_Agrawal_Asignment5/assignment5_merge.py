import pandas as pd

# 1. Merge DataFrames on a common column
df1 = pd.DataFrame({'ID': [1, 2, 3, 4], 'Name': ['Alice', 'Bob', 'Charlie', 'David']})
df2 = pd.DataFrame({'ID': [2, 3, 4, 5], 'Salary': [50000, 60000, 70000, 80000]})
print("DF1:\n", df1)
print("DF2:\n", df2)

merged_df = pd.merge(df1, df2, on='ID', how='inner')
print("\nMerged DataFrame (Inner):\n", merged_df)
print("-" * 50)

# 2. Concatenate along rows and columns
df_a = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
df_b = pd.DataFrame({'C': [5, 6], 'D': [7, 8]})
print("DF A:\n", df_a)
print("DF B:\n", df_b)

concat_rows = pd.concat([df_a, df_b], axis=0, ignore_index=True)
print("\nConcatenated along Rows (axis=0):\n", concat_rows)

concat_cols = pd.concat([df_a, df_b], axis=1)
print("\nConcatenated along Columns (axis=1):\n", concat_cols)