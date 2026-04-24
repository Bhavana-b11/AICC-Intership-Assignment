

import re
import string
import nltk
from nltk.corpus import stopwords

# Step 1: Download stopwords (only needed once)
nltk.download("stopwords")

# Step 2: Define text cleaner function
def text_cleaner(text):
    # Lowercase
    text = text.lower()
    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))
    # Tokenize into words
    words = text.split()
    # Remove stopwords
    stop_words = set(stopwords.words("english"))
    words = [w for w in words if w not in stop_words]
    # Rejoin cleaned words
    return " ".join(words)

# Step 3: Test the cleaner
test_sentences = [
    "Hello!!! How are you today?",
    "OMG, this party was LIT 🔥🔥",
    "I can't wait for the weekend...",
    "Please send me the document ASAP!!!",
    "This food is soooo yummyyy 🍕"
]

print("Text Cleaning Results:\n")
for s in test_sentences:
    print(f"Original: {s}")
    print(f"Cleaned : {text_cleaner(s)}\n")
