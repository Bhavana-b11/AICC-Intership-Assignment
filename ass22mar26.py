
from textblob import TextBlob
import pandas as pd

# Step 1: Define 5 sample movie reviews
reviews = [
    "The movie was absolutely fantastic! Great acting and storyline.",
    "I hated this film. It was boring and too long.",
    "The visuals were stunning, but the plot was weak.",
    "An average movie, not too bad but not great either.",
    "Loved the soundtrack and performances, truly enjoyable!"
]

# Step 2: Analyze sentiment
results = []
for r in reviews:
    blob = TextBlob(r)
    polarity = blob.sentiment.polarity  # ranges from -1 (negative) to +1 (positive)
    if polarity > 0.1:
        sentiment = "Positive"
    elif polarity < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    results.append({"Review": r, "Sentiment": sentiment, "Score": round(polarity, 2)})

# Step 3: Convert results to DataFrame
df = pd.DataFrame(results)

# Step 4: Save to CSV
df.to_csv("movie_review_sentiment.csv.txt", index=False)
print("✅ Sentiment results saved as 'movie_review_sentiment.csv' in your folder!")

# Step 5: Display results neatly
print("\nMovie Review Sentiment Analysis:\n")
print(df.to_string(index=False))
