import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# =========================
# LOAD DATA
# =========================
# Example dataset (replace with your CSV if you have one)
data = {
    "questions": [
        "What is breast cancer?",
        "What are symptoms of breast cancer?",
        "How is breast cancer treated?",
        "Hello",
        "Hi"
    ],
    "answers": [
        "Breast cancer is a disease where cells in the breast grow uncontrollably.",
        "Common symptoms include lumps, pain, or changes in breast shape.",
        "Treatment includes surgery, radiation, and chemotherapy.",
        "Hello! How can I help you?",
        "Hi there! Ask me about breast health."
    ]
}

df = pd.DataFrame(data)

# =========================
# TF-IDF MODEL
# =========================
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["questions"])

# =========================
# CHATBOT FUNCTION
# =========================
def chatbot_response(user_input):
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, X)

    best_match = similarity.argmax()
    score = similarity[0, best_match]

    if score < 0.3:
        return "Sorry, I don’t understand. Please consult a medical professional."

    return df["answers"][best_match]
