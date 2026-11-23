import os
from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_cors import CORS

load_dotenv()

app = Flask(__name__)
CORS(app)


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_message = (data.get("message") or "").strip()

    if not user_message:
        return jsonify({"reply": "Please enter a badminton question."}), 400

    # Replace "MODEL_NAME" with the exact key name before '=' in your .env file
    model_name = os.getenv("MODEL_NAME") or os.getenv("GEMINI_MODEL") or "gemini-2.5-flash-lite"
    return jsonify({
        "reply": f"Connected to Flask! You asked: '{user_message}' (model: {model_name})"
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)