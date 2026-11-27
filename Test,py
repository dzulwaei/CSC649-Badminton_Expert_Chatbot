import sys
from pathlib import Path

# Let this file find chatbot.py inside the src/ folder
sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))

import chatbot

ERROR_REPLY = "Sorry, I encountered an error while trying to answer your question."
FALLBACK_REPLY = "Sorry, I don't have information on that."

# IMPORTANT: use a question that really exists in your dataset
QUESTION = "What is the court size?"


def test_backup_model_works():
    """Primary model is broken on purpose, so the backup must answer."""
    real_model = chatbot.MODEL
    chatbot.MODEL = "fake-model-that-does-not-exist"   # force the primary to fail
    try:
        answer = chatbot.answer_question(QUESTION)
    finally:
        chatbot.MODEL = real_model                     # always restore it

    print("Bot said:", answer)
    assert answer != ERROR_REPLY, "Backup model also failed"
    assert answer != FALLBACK_REPLY, "Question did not match the dataset"


def test_both_models_fail():
    """Both models are broken on purpose, so the error message must appear."""
    real_model, real_backup = chatbot.MODEL, chatbot.FALLBACK_MODEL
    chatbot.MODEL = "fake-model-one"
    chatbot.FALLBACK_MODEL = "fake-model-two"
    try:
        answer = chatbot.answer_question(QUESTION)
    finally:
        chatbot.MODEL, chatbot.FALLBACK_MODEL = real_model, real_backup

    print("Bot said:", answer)
    assert answer == ERROR_REPLY


if __name__ == "__main__":
    test_backup_model_works()
    print("PASS: backup model works\n")
    test_both_models_fail()
    print("PASS: error message shown when both fail")