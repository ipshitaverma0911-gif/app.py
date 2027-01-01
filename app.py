from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
CORS(app)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.route("/")
def home():
    return "ApNa.GpT backend is running!"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    if not user_message.strip():
        return jsonify({"error": "Please enter a message"}), 400

    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=user_message
        )

        return jsonify({
            "reply": response.output_text
        })

    except Exception as error:
        return jsonify({"error": "AI service is temporarily unavailable"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
