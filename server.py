### CHECKED
import sys
from flask import Flask, request, jsonify
from pathlib import Path
from flask_cors import CORS
sys.path.append(str(Path(__file__).resolve().parent/"src"))  # Add src/ to the Python path for imports
from chatbot import answer_question

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})


@app.route("/chat", methods=["POST", "OPTIONS"])
def chat():
    if request.method == "OPTIONS":
        return jsonify({"status": "ok"}), 200

    data = request.get_json(silent=True) or {}
    user_message = (data.get("message") or "").strip()

    if not user_message:
        return jsonify({"reply": "Please enter a badminton question."}), 400

    try:
        reply = answer_question(user_message)
    except Exception as e:   # always answer with JSON so the frontend can show a message
        print(f"Unhandled error in /chat: {e}")
        return jsonify({"reply": "Sorry, something went wrong on the server."}), 500
    return jsonify({"reply": reply}), 200

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
