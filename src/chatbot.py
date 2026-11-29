# Imports
# os reads environment variables, pathlib builds file paths, dotenv loads .env,
# and google.genai provides access to the Gemini API.
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Import the local retrieval and prompt-building helpers.
try:
    from .retrieval import load_dataset, build_index, find_matches
    from .prompt import build_prompt, check_small_talk, FALLBACK_REPLY
except ImportError:
    from retrieval import load_dataset, build_index, find_matches
    from prompt import build_prompt, check_small_talk, FALLBACK_REPLY

# Environment and configuration
# Load values such as GEMINI_API_KEY and similarity settings from a .env file.
load_dotenv(override=True)  # Override any existing environment variables for testing

# Select the Gemini model and minimum similarity score from environment variables.
MODEL = os.getenv("MODEL_NAME")
FALLBACK_MODEL = os.getenv("FALLBACK_MODEL_NAME")
THRESHOLD = float(os.getenv("SIMILARITY_THRESHOLD", 0.1))

# Resolve the dataset location relative to this chatbot source file.
DATASET_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "badminton_rule_dataset.csv"
)


# Dataset startup checks
# Stop with a clear error if the required CSV has not been placed in data/.
if not DATASET_PATH.exists():
    raise FileNotFoundError(
        f"Dataset file not found at {DATASET_PATH}. "
        "Please ensure the dataset is present."
    )

# Load the CSV once and pre-build its search index for fast repeated queries.
df = load_dataset(DATASET_PATH)
model, matrix = build_index(df)


def get_client():
    """Create and return an authenticated Gemini API client."""
    # The API key is required; fail clearly instead of sending an unauthenticated call.
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise ValueError(
            "GEMINI_API_KEY is not set. Copy .env.example to .env and add your key."
        )
    return genai.Client(api_key=key)


def ask_model(model_name, prompt):
    """Send the prompt to one Gemini model and return its text."""
    client = get_client()
    response = client.models.generate_content(
        model=model_name,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0.2),
    )
    text = (response.text or "").strip()   # response.text can be None if the reply was blocked
    if not text:
        raise ValueError("Gemini returned an empty response.")
    return text


def answer_question(user_question):
    """Return a grounded answer for a user's badminton question."""
    # 1. Ignore empty input
    if not user_question or not user_question.strip():
        return "Please type a question."

    # 2. Small talk is answered locally (no model call)
    quick = check_small_talk(user_question)
    if quick:
        return quick

    # 3. Retrieve the dataset entries most similar to the question
    matches = find_matches(user_question, df, model, matrix, min_similarity=THRESHOLD)
    if not matches:
        return FALLBACK_REPLY

    # 4. Combine the system rules, retrieved context, and question into a prompt
    prompt = build_prompt(user_question, matches)

    # 5. Ask Gemini: try the primary model first, then the fallback model
    for model_name in (MODEL, FALLBACK_MODEL):
        if not model_name:      # skip if the name is missing in .env
            continue
        try:
            return ask_model(model_name, prompt)
        except Exception as e:
            print(f"Model '{model_name}' failed: {e}")

    # Every configured model failed (or none is configured)
    return "Sorry, I encountered an error while trying to answer your question."


# Optional command-line interface
# This block is disabled as a triple-quoted string and can be uncommented to
# run the chatbot directly in a terminal.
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

