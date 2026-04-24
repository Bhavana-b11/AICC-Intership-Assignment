# Assignment: Text Challenges
# Date: 20/03/2026

import re
import pandas as pd

# Step 1: Collect messy sentences
sentences = [
    "OMG this party was lit 🔥🔥",
    "Brooo u r gr8 😂",
    "C u l8r at the mall",
    "Thx 4 ur hlp!!",
    "IDK what’s goin on rn",
    "Wanna grab sumthin 2 eat?",
    "He’s sooo coool 😎",
    "Pls send me d doc asap",
    "Yaar kal movie mast thi 🤩",
    "Gr8 job dude!!!",
    "Luv this songggg ❤️",
    "Hahaha u r crazyyy 🤪",
    "Cant w8 4 the wknd",
    "Gud mrnggg 🌞",
    "Wht r u doin??",
    "This food is yummyyy 🍕",
    "Lolzzz that was epic",
    "Hw r u??",
    "Tmrw we hv clss at 9",
    "Sry fr late reply 🙏"
]

# Step 2: Define slang/abbreviation dictionary
slang_dict = {
    "omg": "oh my god",
    "lit": "amazing",
    "u": "you",
    "r": "are",
    "gr8": "great",
    "c": "see",
    "l8r": "later",
    "thx": "thanks",
    "hlp": "help",
    "idk": "i do not know",
    "rn": "right now",
    "pls": "please",
    "doc": "document",
    "asap": "as soon as possible",
    "luv": "love",
    "cant": "cannot",
    "w8": "wait",
    "wknd": "weekend",
    "gud": "good",
    "wht": "what",
    "hw": "how",
    "tmrw": "tomorrow",
    "hv": "have",
    "clss": "class",
    "sry": "sorry",
    "mast": "awesome"
}

# Step 3: Preprocessing function
def clean_text(text):
    # Lowercase
    text = text.lower()
    # Remove emojis and special characters
    text = re.sub(r'[^\w\s]', '', text)
    # Replace slang
    words = text.split()
    words = [slang_dict.get(w, w) for w in words]
    # Fix elongated words (reduce repeated letters)
    words = [re.sub(r'(.)\1{2,}', r'\1', w) for w in words]
    return " ".join(words)

# Step 4: Apply preprocessing
cleaned_sentences = [clean_text(s) for s in sentences]

# Step 5: Create DataFrame for comparison
df = pd.DataFrame({"Original": sentences, "Cleaned": cleaned_sentences})

# Step 6: Save to CSV
df.to_csv("text_challenges_cleaned.csv.txt", index=False)
print("✅ Cleaned dataset saved as 'text_challenges_cleaned.csv.txt' in your folder!")

# Step 7: Display results
print("\nText Preprocessing Results:\n")
print(df.to_string(index=False))
