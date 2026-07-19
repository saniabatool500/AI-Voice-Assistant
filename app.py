from flask import Flask, render_template, request, jsonify
from llm import get_ai_response
from tts import text_to_speech
import os

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    try:

        data = request.get_json()

        user_message = data.get("message", "").strip()

        if user_message == "":
            return jsonify({
                "reply": "Please type something first."
            })

        # AI Response
        ai_reply = get_ai_response(user_message)

        # Convert AI reply to voice
        audio_file = text_to_speech(ai_reply)

        return jsonify({

            "reply": ai_reply,

            "audio": audio_file

        })

    except Exception as e:

        return jsonify({

            "reply": str(e)

        })


if __name__ == "__main__":

    app.run(debug=True)