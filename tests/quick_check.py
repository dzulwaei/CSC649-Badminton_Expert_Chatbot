#!/usr/bin/env python3
"""
Quick check: run 10 sample questions through the chatbot and compare the replies
with the expected answers in tests/quick_questions.json.

Run from the project root (needs .env with GEMINI_API_KEY and MODEL_NAME):
    python tests/quick_check.py

How a reply is judged:
  small_talk / off_topic / not_in_dataset -> must equal expected_answer exactly
  qa -> Gemini rewords answers, so it must contain every key fact in "must_contain"
        (an inner list means any one of the alternatives is fine)
Exit code: 0 if every question passed, 1 otherwise.
"""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

try:
    from chatbot import answer_question
except Exception as exc:
    sys.exit(f"Could not load the chatbot: {type(exc).__name__}: {exc}\n"
             "Check that dependencies are installed and .env contains GEMINI_API_KEY and MODEL_NAME.")


def norm(text):
    text = text.replace("\u2019", "'").replace("\u2018", "'")
    return " ".join(text.lower().split())


def has(fact, reply):
    if isinstance(fact, list):
        return any(has(f, reply) for f in fact)
    return norm(fact) in reply


def check(case, reply):
    """Return a list of problems (empty list = pass)."""
    r = norm(reply)
    if case["type"] == "qa":
        return [f"missing: {' or '.join(f) if isinstance(f, list) else f}"
                for f in case["must_contain"] if not has(f, r)]
    return [] if r == norm(case["expected_answer"]) else ["reply is not the expected text"]


def main():
    cases = json.loads((Path(__file__).parent / "quick_questions.json").read_text(encoding="utf-8"))
    passed = 0
    for case in cases:
        reply = answer_question(case["question"])
        problems = check(case, reply)
        passed += not problems
        print(f"[{'PASS' if not problems else 'FAIL'}] {case['id']:>2}. {case['question']}")
        if problems:
            print(f"        {'; '.join(problems)}")
            print(f"        expected: {case['expected_answer']}")
            print(f"        got:      {reply}")
        if case["type"] != "small_talk":
            time.sleep(1)  # be gentle with the Gemini rate limit
    print(f"\n{passed}/{len(cases)} passed")
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    sys.exit(main())
