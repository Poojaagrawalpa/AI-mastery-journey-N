import pandas as pd
import numpy as np

# 1. Resample to compute monthly mean
dates1 = pd.date_range(start='2026-01-01', periods=100, freq='D')
df1 = pd.DataFrame(np.random.randint(10, 100, size=(100, 1)), index=dates1, columns=['Value'])
monthly_mean = df1.resample('M').mean()
print("Monthly Mean Resampled:\n", monthly_mean)
print("-" * 50)

# 2. Rolling mean with 7-day window
dates2 = pd.date_range(start='2021-01-01', end='2021-12-31', freq='D')
df2 = pd.DataFrame(np.random.randint(10, 100, size=(len(dates2), 1)), index=dates2, columns=['Value'])
df2['Rolling_Mean_7D'] = df2['Value'].rolling(window=7).mean()