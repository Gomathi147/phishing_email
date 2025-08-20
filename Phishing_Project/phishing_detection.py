# phishing_email_checker.py
# Simplified version - directly take user input

import re
import string
import joblib
import nltk
from nltk.corpus import stopwords

# ------------------------------------------------------------
# 0) Make sure stopwords are available
# ------------------------------------------------------------
try:
    _ = stopwords.words('english')
except LookupError:
    nltk.download('stopwords')

STOPWORDS = set(stopwords.words('english'))

# ------------------------------------------------------------
# 1) Text cleaning function
# ------------------------------------------------------------
URL_RE = re.compile(r"https?://\S+|www\.\S+")
HTML_RE = re.compile(r"<.*?>")
PUNCT_TABLE = str.maketrans('', '', string.punctuation)

def clean_text(text: str) -> str:
    text = text.lower()
    text = URL_RE.sub(' ', text)      # remove URLs
    text = HTML_RE.sub(' ', text)     # remove HTML tags
    text = text.translate(PUNCT_TABLE)  # remove punctuation
    text = re.sub(r"\b\d+\b", " ", text)  # remove isolated digits
    tokens = [t for t in text.split() if t not in STOPWORDS]
    return " ".join(tokens)

# ------------------------------------------------------------
# 2) Load trained model & vectorizer
# ------------------------------------------------------------
model = joblib.load("phish_model.joblib")
vectorizer = joblib.load("tfidf_vectorizer.joblib")

# ------------------------------------------------------------
# 3) Ask user for email text
# ------------------------------------------------------------
while True:
    user_email = input("\nPaste an email text to classify (blank to exit): \n> ")
    if not user_email.strip():
        break

    clean = clean_text(user_email)
    vec = vectorizer.transform([clean])
    pred = model.predict(vec)[0]

    print("Prediction:", "Phishing 🚨" if pred == 1 else "Safe ✅")

print("\nDone.")
