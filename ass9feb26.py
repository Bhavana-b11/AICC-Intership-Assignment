# Assignment: Data Doctor
# Date: 26/02/2026

import pandas as pd

# Sample dataset with issues
data = {
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Bob"],
    "Age": [20, None, 19, 22, 20, None],
    "Marks": [85, 92, None, 88, 55, 92],
    "Hobby": ["Reading", "painting", "Reading", "Sports", "PAINTING", "painting"]
}

df = pd.DataFrame(data)

print("Original Dataset:\n")
print(df)

# --- Step 1: Handle Missing Values ---
# Fill missing Age with average age, Marks with median
df["Age"].fillna(df["Age"].mean(), inplace=True)
df["Marks"].fillna(df["Marks"].median(), inplace=True)

# --- Step 2: Remove Duplicates ---
df.drop_duplicates(inplace=True)

# --- Step 3: Standardize Text ---
df["Hobby"] = df["Hobby"].str.lower().str.strip()

print("\nCleaned Dataset:\n")
print(df)

# --- Insights ---
print("\n--- Why Cleaning Matters ---")
print("1. Missing values can distort averages and lead to incorrect analysis.")
print("2. Duplicates inflate counts and misrepresent trends.")
print("3. Standardizing text ensures consistency (e.g., 'Painting' vs 'painting').")
print("4. Clean data improves accuracy of ML models and statistical results.")
print("5. Overall, data cleaning makes datasets reliable and ready for analysis.")
