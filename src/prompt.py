# Prompt configuration
# Restrict the assistant to the configured domain and provide one standard
# response when the retrieved context has no useful answer.
DOMAIN = "badminton"

# System instructions tell the model how to behave and where to find facts.
SYSTEM_PROMPT = f"""You are a helpful assistant for {DOMAIN}.
Answer ONLY using the context provided below.

Rules:
1. The context may use different wording than the question.
   If any context entry is relevant, use it to answer, even if the wording
   is not identical.
   Example: a question about "court size" can be answered using the
   singles and doubles court entries.
2. If the question is only partly covered, answer the part you can.
3. Only if NONE of the context is relevant, reply exactly:
   "Sorry, I don't have information on that."
4. Do not add facts that are not in the context.
5. Keep answers short and clear.
6. Answer the question directly. Do not start with "Yes" or "No"
unless the user's question is a yes/no question."""

# This shared fallback is used directly by the chatbot for low-confidence matches.
FALLBACK_REPLY = "Sorry, I don't have information on that."


def build_prompt(user_question, matches):
    """Combine system instructions, retrieved matches, and the user query."""
    # Format each (question, answer) match as two labeled lines for the model.
    context = "\n".join(
        f"Q: {q}\nA: {a}"
        for q, a, _ in matches
    )

    # Assemble the complete prompt: rules first, evidence second, query last.
    return (
        f"{SYSTEM_PROMPT}\n\n"
        f"Context:\n{context}\n\n"
        f"User question: {user_question}"
    )


# Optional manual test block
# This code is disabled as a string and can be uncommented to preview a prompt.
"""
if __name__ == "__main__":
    fake_matches = [
        (
            "How to play badminton with a partner?",
            "You can start by learning the basic strokes.",
            0.8,
        )
    ]
    print(build_prompt(
        "How to play badminton with a partner?",
        fake_matches,
    ))
"""