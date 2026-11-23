from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DEFAULT_PATH = Path(__file__).resolve().parent.parent / "data" / "badminton_rule_dataset.csv"

def load_dataset(path=DEFAULT_PATH):
    return pd.read_csv(path)

def build_index(df):
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(df["Question"])
    return vectorizer, matrix

def find_matches(user_question, df, vectorizer, matrix, top_k=3):
    query_vec = vectorizer.transform([user_question])
    scores = cosine_similarity(query_vec, matrix)[0]
    best = scores.argsort()[::-1][:top_k]
    return [(df.iloc[i]["Question"], df.iloc[i]["Answer"], scores[i]) for i in best]
"""
if __name__ == "__main__":
    csv_path = Path(__file__).resolve().parent.parent / "data" / "badminton_dataset.csv"
    df = load_dataset(csv_path)
    vectorizer, matrix = build_index(df)

    tests = [
        "How to play badminton with a partner?",
        "What are the rules of badminton?",
        "What is the history of badminton?",
    ]

    for question in tests:
        print("\nUser:", question)
        for q, a, score in find_matches(question, df, vectorizer, matrix, top_k=2):
            print(f"  {score:.2f} | {a}")
"""

        