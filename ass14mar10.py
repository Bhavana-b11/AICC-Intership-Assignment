

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Step 1: Create a small dataset
data = {
    "Email": [
        "Win a free iPhone now",
        "Meeting scheduled at 10 AM",
        "Limited time offer, buy now",
        "Your invoice for last month",
        "Congratulations, you won a prize",
        "Project deadline reminder"
    ],
    "Label": ["Spam", "Not Spam", "Spam", "Not Spam", "Spam", "Not Spam"]
}

df = pd.DataFrame(data)

# Step 2: Save dataset to CSV file
df.to_csv("spam_dataset.csv.txt", index=False)
print("✅ Dataset saved as 'spam_dataset.csv.txt' in your folder!")

# Step 3: Convert text into features (Bag of Words)
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df["Email"])
y = df["Label"]

# Step 4: Train a simple Naive Bayes classifier
model = MultinomialNB()
model.fit(X, y)

# Step 5: Test with new emails
test_emails = [
    "Free offer just for you",
    "Team meeting tomorrow at 9 AM"
]
X_test = vectorizer.transform(test_emails)
predictions = model.predict(X_test)

# Step 6: Show results
for email, label in zip(test_emails, predictions):
    print(f"Email: '{email}' → Classified as: {label}")

# Step 7: Data Story
print("\n--- Data Story ---")
print("1. Features: Keywords like 'free', 'win', 'offer' often indicate spam.")
print("2. Data: We trained on a small labeled dataset of spam vs. not spam emails.")
print("3. Mistakes: Legitimate offers may be flagged as spam (false positives).")
print("4. Spam emails without obvious keywords may slip through (false negatives).")
print("5. This shows how ML can automate spam detection but still needs careful tuning.")
