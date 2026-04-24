

from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

# Step 1: Define 5 sample documents
documents = [
    "Machine learning is transforming education with personalized learning.",
    "Healthcare uses machine learning to predict diseases and improve treatment.",
    "Shopping websites apply recommendation systems using machine learning.",
    "Social media platforms use AI and machine learning for content moderation.",
    "Finance relies on machine learning for fraud detection and risk management."
]

# Step 2: Apply TF-IDF
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(documents)

# Step 3: Convert to DataFrame
df = pd.DataFrame(tfidf_matrix.toarray(), columns=vectorizer.get_feature_names_out())

# Step 4: Identify top keywords per document
top_keywords = {}
for i, doc in enumerate(documents):
    scores = df.iloc[i]
    sorted_scores = scores.sort_values(ascending=False)
    top_words = sorted_scores.head(3).index.tolist()
    top_keywords[f"Document {i+1}"] = top_words

# Step 5: Display results
print("Top Keywords per Document:\n")
for doc, words in top_keywords.items():
    print(f"{doc}: {', '.join(words)}")

# Step 6: Explanation
print("\n--- Explanation ---")
print("TF-IDF (Term Frequency–Inverse Document Frequency) highlights words that are important in a document but not common across all documents.")
print("For example:")
print("- 'personalized' appears only in the education document, so it gets a high score there.")
print("- 'fraud' is unique to finance, making it a top keyword.")
print("- 'recommendation' is specific to shopping websites, so it stands out.")
