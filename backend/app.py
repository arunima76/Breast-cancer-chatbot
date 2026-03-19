from flask import Flask, jsonify, request
import processor

app = Flask(__name__)
app.config["SECRET_KEY"] = "enter-a-very-secretive-key-3479373"


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Breast Cancer Chatbot backend is running"
    })


@app.route("/chatbot", methods=["POST"])
def chatbot_response():
    try:
        question = request.form.get("question", "").strip()

        if not question:
            return jsonify({
                "response": "Please enter a question."
            }), 400

        response = processor.chatbot_response(question)

        return jsonify({
            "response": response
        })

    except Exception as e:
        return jsonify({
            "response": f"Error: {str(e)}"
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8888, debug=True)
