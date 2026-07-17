import pandas as pd
import numpy as np

# 1. Pivot Table: Sum of 'Value' for each 'Category' by 'Date'
df1 = pd.DataFrame({
    'Date': pd.date_range(start='2026-01-01', periods=6, freq='D').repeat(2),
    'Category': np.random.choice(['Furniture', 'Technology'], size=12),
    'Value': np.random.randint(10, 100, size=12)
})
print("Original DataFrame 1:\n", df1)

pivot1 = df1.pivot_table(index='Date', columns='Category', values='Value', aggfunc='sum')
print("\nPivot Table 1 (Sum of Value):\n", pivot1)
print("-" * 50)

# 2. Pivot Table: Mean 'Revenue' for each 'Quarter' by 'Year'
df2 = pd.DataFrame({
    'Year': [2024, 2024, 2025, 2025, 2024, 2025],
    'Quarter': ['Q1', 'Q2', 'Q1', 'Q2', 'Q1', 'Q2'],
    'Revenue': [10000, 15000, 11000, 17000, 12000, 18000]
})
print("Original DataFrame 2:\n", df2)

pivot2 = df2.pivot_table(index='Year', columns='Quarter', values='Revenue', aggfunc='mean')
print("\nPivot Table 2 (Mean Revenue):\n", pivot2)