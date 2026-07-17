import pandas as pd
import numpy as np

# 1. Basic indexing/slicing on MultiIndex
arrays = [['Class_A', 'Class_A', 'Class_B', 'Class_B'], ['Boy', 'Girl', 'Boy', 'Girl']]
index = pd.MultiIndex.from_arrays(arrays, names=('Class', 'Gender'))
df1 = pd.DataFrame(np.random.randint(50, 100, size=(4, 2)), index=index, columns=['Math', 'Science'])
print("MultiIndex DataFrame:\n", df1)
print("\nSlice for Class_A:\n", df1.loc['Class_A'])
print("-" * 50)

# 2. Compute sum of values for Category and SubCategory
categories = ['Furniture', 'Furniture', 'Office Supplies', 'Office Supplies']
subcategories = ['Chairs', 'Tables', 'Paper', 'Pens']
index2 = pd.MultiIndex.from_arrays([categories, subcategories], names=('Category', 'SubCategory'))
df2 = pd.DataFrame(np.random.randint(100, 500, size=(4, 1)), index=index2, columns=['Sales'])
print("DataFrame:\n", df2)

# Sum grouped by level
print("\nSum by Category:\n", df2.groupby(level='Category').sum())
print("\nSum by SubCategory:\n", df2.groupby(level='SubCategory').sum())