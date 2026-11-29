# Imports
# Path provides cross-platform file paths, pandas loads the CSV, sentence-transformers
# turns questions into embedding vectors, and scikit-learn compares their similarity.
from pathlib import Path

import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# Dataset configuration
# Resolve the data file relative to this source file so the path works
# regardless of the directory from which the application is started.
DEFAULT_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "badminton_rule_dataset.csv"
)

MODEL_NAME = "all-MiniLM-L6-v2"  # Pre-trained model for sentence embeddings
model = SentenceTransformer(MODEL_NAME)

def load_dataset(path=DEFAULT_PATH):
    """Load the badminton question-and-answer dataset from a CSV file."""
    # pandas reads the CSV into a table (DataFrame) with Question and Answer columns.
    df = pd.read_csv(path, usecols=["Question", "Answer"])
    return df.dropna().reset_index(drop=True)   # skip any blank rows


def build_index(df):
    """Convert all questions in the dataset into a matrix of vector embeddings."""
    # Use the pre-trained model to encode each question into a vector.
    matrix = model.encode(df["Question"].tolist())
    return model, matrix


def find_matches(user_question, df, model, matrix, top_k=3, min_similarity=0.3):
    """Find the dataset entries whose questions are most similar to the user."""
    # Convert the user's question with the same embedding model used to build the index.
    query_vec = model.encode([user_question])

    # Calculate a cosine-similarity score between the query and every dataset question.
    scores = cosine_similarity(query_vec, matrix)[0]

    # Sort descending and keep only the requested number of highest-scoring entries.
    best = scores.argsort()[::-1][:top_k]

    # Return each match as (question, answer, score) for use by the chatbot.
    return [
        (df.iloc[i]["Question"], df.iloc[i]["Answer"], scores[i])
        for i in best
        if scores[i] >= min_similarity  # Filter out any matches with similarity below the threshold
    ]


# Optional manual test block
# This code is intentionally disabled as a triple-quoted string. It can be
# uncommented while developing to test retrieval independently of the chatbot.
"""
if __name__ == "__main__":
    csv_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "badminton_rule_dataset.csv"
    )
    df = load_dataset(csv_path)
    embedder, matrix = build_index(df)

    tests = [
        "How to play badminton with a partner?",
        "What are the rules of badminton?",
        "What is the history of badminton?",
    ]

    for question in tests:
        print("\nUser:", question)
        for q, a, score in find_matches(
            question, df, embedder, matrix, top_k=2
        ):
            print(f"  {score:.2f} | {a}")
"""

        
