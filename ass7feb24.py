import pandas as pd

# Load dataset (replace 'data.csv' with your file name)
df = pd.read_csv("dataset.csv.txt")

# Display top rows
print("Top 5 Rows:\n")
print(df.head())

# Find column with highest value (numeric only)
numeric_cols = df.select_dtypes(include=['number'])
highest_col = numeric_cols.max().idxmax()
highest_value = numeric_cols.max().max()
print(f"\nColumn with highest value: {highest_col} ({highest_value})")

# Count missing values
print("\nMissing Values per Column:\n")
print(df.isnull().sum())

# Generate insights
print("\n--- Insights ---")
print(f"1. Dataset contains {df.shape[0]} rows and {df.shape[1]} columns.")
print(f"2. The column '{highest_col}' has the highest recorded value: {highest_value}.")
print(f"3. There are {df.isnull().sum().sum()} total missing values across the dataset.")
print(f"4. Numeric columns available: {list(numeric_cols.columns)}")
print(f"5. Average values per numeric column:\n{numeric_cols.mean()}")
