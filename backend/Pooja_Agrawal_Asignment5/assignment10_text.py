import pandas as pd

# 1. Convert text strings to uppercase
text_series = pd.Series(['apple', 'banana', 'cherry', 'date', 'elderberry'])
print("Original Series:\n", text_series)

uppercase_series = text_series.str.upper()
print("\nUppercase Series:\n", uppercase_series)
print("-" * 50)

# 2. Extract the first three characters of each string
extracted_series = text_series.str[:3]
print("Extracted (First 3 characters):\n", extracted_series)