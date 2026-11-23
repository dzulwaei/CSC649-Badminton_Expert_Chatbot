DOMAIN = "badminton"
SYSTEM_PROMPT = f"""You are a helpful assistant for {DOMAIN}.
Answer ONLY using the context provided below.
If the context does not contain the answer, reply exactly:
"Sorry, I don't have information on that."
Keep answers short and clear."""

FALLBACK_REPLY = "Sorry, I don't have information on that."

def build_prompt(user_question, matches):
    context = "\n".join(f"Q: {q}\nA: {a}" for q, a, _ in matches)
    return (
        f"{SYSTEM_PROMPT}\n\n"
        f"Context:\n{context}\n\n"
        f"User question: {user_question}")

"""
if __name__ == "__main__":
    fake_matches = [("How to play badminton with a partner?", "You can start by learning the basic strokes.", 0.8)]
    print(build_prompt("How to play badminton with a partner?", fake_matches))
"""