# Assignment: ML Idea Generator
# Date: 02/03/2026

import pandas as pd

# Step 1: Create dataset of ML ideas
data = {
    "Domain": [
        "College", "College",
        "Healthcare", "Healthcare",
        "Shopping", "Shopping"
    ],
    "Problem": [
        "Student Performance Prediction",
        "Course Recommendation System",
        "Disease Risk Prediction",
        "Medical Image Classification",
        "Product Recommendation Engine",
        "Fraud Detection in Transactions"
    ],
    "Input": [
        "Past grades, attendance, study hours, participation",
        "Student interests, past courses, career goals",
        "Patient age, medical history, lifestyle habits, lab results",
        "X-rays, MRI scans, CT images",
        "Browsing history, purchase history, customer demographics",
        "Transaction amount, location, device used, purchase pattern"
    ],
    "Output": [
        "Predicted final exam score / pass-fail",
        "Suggested courses tailored to student profile",
        "Probability of developing a disease (e.g., diabetes risk score)",
        "Detection of anomalies (e.g., tumor present / not present)",
        "Personalized product suggestions",
        "Flagged transaction as 'normal' or 'suspicious'"
    ]
}

# Step 2: Convert to DataFrame
df = pd.DataFrame(data)

# Step 3: Print table
print("ML Problem Ideas Table:\n")
print(df.to_string(index=False))

# Step 4: Save table to CSV file
df.to_csv("ml_ideas.csv.txt", index=False)
print("\n✅ Table saved as 'ml_ideas.csv.txt' in your folder!")

# Step 5: Short Data Story
print("\n--- Data Story ---")
print("In College, ML personalizes learning and predicts outcomes.")
print("In Healthcare, ML improves early diagnosis and preventive care.")
print("In Shopping, ML enhances customer experience while ensuring safety.")
