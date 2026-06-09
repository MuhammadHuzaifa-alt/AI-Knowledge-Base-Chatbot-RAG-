from flask import Flask, render_template, request, jsonify
from chatbot.chain import get_chat_chain

app = Flask(__name__)

# Initialize chatbot chain once
chain = get_chat_chain()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    try:
        data = request.get_json()

        # ✅ Input validation (VERY IMPORTANT)
        if not data or "message" not in data:
            return jsonify({"response": "Invalid request. No message provided."}), 400

        user_message = data["message"]

        if not user_message.strip():
            return jsonify({"response": "Empty message received."}), 400

        # Optional session id (for future upgrade)
        session_id = data.get("session_id", "default")

        # Call chatbot chain
        result = chain(user_message, session_id=session_id)

        return jsonify({
            "response": result["result"]
        })

    except Exception as e:
        # Prevent full crash
        return jsonify({
            "response": f"Server error: {str(e)}"
        }), 500


if __name__ == "__main__":
    app.run(debug=True)