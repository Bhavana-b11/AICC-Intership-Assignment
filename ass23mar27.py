

import spacy

# Step 1: Load English model
nlp = spacy.load("en_core_web_md")  # medium model has word vectors

# Step 2: Define word pairs
pairs = [
    ("car", "automobile"),
    ("happy", "joyful"),
    ("dog", "puppy"),
    ("teacher", "professor"),
    ("book", "library")
]

# Step 3: Compute similarity
print("Semantic Similarity Results:\n")
for w1, w2 in pairs:
    token1 = nlp(w1)[0]
    token2 = nlp(w2)[0]
    similarity = token1.similarity(token2)
    print(f"{w1} – {w2}: {similarity:.2f}")
