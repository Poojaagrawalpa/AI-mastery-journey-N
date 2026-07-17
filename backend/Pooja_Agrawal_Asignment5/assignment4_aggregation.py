import pandas as pd
import numpy as np

# 1. Group by 'Category' and compute sum and mean of 'Value'
categories = ['A', 'B', 'C']
df1 = pd.DataFrame({
    'Category': np.random.choice(categories, size=10),
    'Value': np.random.randint(1, 100, size=10)
})
print("DataFrame 1:\n", df1)

grouped1 = df1.groupby('Category')['Value'].agg(['sum', 'mean'])
print("\nAggregated Value by Category:\n", grouped1)
print("-" * 50)

# 2. Group by Category and compute total sales
products = ['Laptop', 'Phone', 'Tablet']
sales_categories = ['Electronics', 'Mobile', 'Electronics']
df2 = pd.DataFrame({
    'Product': np.random.choice(products, size=10),
    'Category': np.random.choice(sales_categories, size=10),
    'Sales': np.random.randint(100, 1000, size=10)
})
print("DataFrame 2:\n", df2)

total_sales = df2.groupby('Category')['Sales'].sum()
print("\nTotal Sales by Category:\n", total_sales)