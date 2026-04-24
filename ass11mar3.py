import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Step 1: Create dataset (Study Hours vs Marks)
data = {
    "StudyHours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Marks":      [35, 40, 50, 55, 60, 65, 70, 80, 85, 90]
}

df = pd.DataFrame(data)
print("Dataset:\n")
print(df)

# Step 2: Save dataset to CSV file
df.to_csv("study_hours_marks.csv.txt", index=False)
print("\n✅ Dataset saved as 'study_hours_marks.csv.txt' in your folder!")

# Step 3: Identify features (X) and labels (y)
X = df[["StudyHours"]]   # Feature
y = df["Marks"]          # Label

# Step 4: Train a simple linear regression model
model = LinearRegression()
model.fit(X, y)

# Step 5: Predict marks for new study hours
predicted_marks = model.predict([[7]])
print(f"\nPredicted Marks for 7 study hours: {predicted_marks[0]:.2f}")

# Step 6: Plot dataset and regression line
plt.scatter(df["StudyHours"], df["Marks"], color="blue", label="Actual Data")
plt.plot(df["StudyHours"], model.predict(X), color="red", label="Regression Line")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.legend()
plt.show()

# Step 7: Data Story
print("\n--- Data Story ---")
print("1. Study hours are the feature (input).")
print("2. Marks are the label (output).")
print("3. The regression line shows a positive relationship: more study hours → higher marks.")
print("4. For example, 7 hours of study predicts ~70 marks.")
print("5. This demonstrates how ML can model simple cause-effect relationships.")
