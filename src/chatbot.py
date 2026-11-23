import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

from retrieval import load_dataset, build_index, find_matches
from prompt import build_prompt, FALLBACK_REPLY

load_dotenv()  # Load environment variables from .env file

MODEL = os.getenv("MODEL_NAME")
THRESHOLD = float(os.getenv("SIMILARITY_THRESHOLD", 0.1))

DATASET_PATH = Path(__file__).resolve().parent.parent / "data" / "badminton_rule_dataset.csv"

if not DATASET_PATH.exists():
    raise FileNotFoundError(f"Dataset file not found at {DATASET_PATH}. Please ensure the dataset is present.")

df = load_dataset(DATASET_PATH)
vectorizer, matrix = build_index(df)


def get_client():
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise ValueError("GEMINI_API_KEY is not set in the environment variables.")
    return genai.Client(api_key=key)

client = get_client()


def answer_question(user_question):
    matches = find_matches(user_question, df, vectorizer, matrix)
    if not matches or matches[0][2] < THRESHOLD:
        return FALLBACK_REPLY
    try:
        prompt = build_prompt(user_question, matches)
        response = client.models.generate_content(model=MODEL, contents=prompt)
        return response.text.strip()
    except Exception as e:
        print(f"Error during API call: {e}")
        return "Sorry, I encountered an error while trying to answer your question."

"""
if __name__ == "__main__":
    print("Welcome to the Badminton Expert Chatbot! Type 'exit' to quit.")
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() == "exit":
            print("Thank you for using the Badminton Expert Chatbot. Goodbye!")
            break
        print(f"Bot: {answer_question(user_input)}")
"""